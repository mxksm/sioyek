"""Exercise so against isolated terminal Neovim sessions."""
import os
from pathlib import Path
import pty
import select
import subprocess
import tempfile
import time
import unittest

HELPER = Path(__file__).resolve().parents[1] / "commands/focus_latex.lua"


class FocusLatex(unittest.TestCase):
    def test_reuse_exact_file_across_tabs(self):
        tmp = tempfile.TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        root = Path(tmp.name).resolve()
        env = dict(os.environ, XDG_CACHE_HOME=str(root), TERM="xterm-256color")
        registry = root / "vimtex/nvim_servernames.log"
        registry.parent.mkdir()
        registry.write_text(f"{root}/stale\n")

        stub = root / "compiler.vim"
        stub.write_text("""let b:running = 0
let b:starts = 0
let b:map = ''
let b:vimtex = {'compiler': {'name': 'latexmk', 'is_running': {-> b:running}, 'get_file': {ext -> b:map == ext ? 'main.' . ext : ''}}}
function! StartCompile(bang, opts)
  let b:opts = a:opts
  let b:starts += 1
  let b:running = 1
  let b:bang = a:bang
endfunction
command! -buffer -bang -nargs=* VimtexCompile call StartCompile(<bang>0, <q-args>)
""")

        def query(server, expr):
            return subprocess.run(["nvim", "--server", server, "--remote-expr", expr],
                                  capture_output=True, text=True, timeout=3, env=env).stdout.strip()

        for pane in ("101", "202"):
            source = root / f"author's project {pane}" / "main.tex"
            source.parent.mkdir()
            source.write_text("first\nsecond\n")
            server = root / pane
            master, slave = pty.openpty()
            self.addCleanup(os.close, master)
            self.addCleanup(os.close, slave)
            proc = subprocess.Popen(
                ["nvim", "-u", "NONE", "-i", "NONE", "-n", "--listen", server,
                 "-c", "call cursor(2,1)", "-S", stub, "-c", "tabnew", "--", source],
                stdin=slave, stdout=slave, stderr=slave, env=dict(env, WEZTERM_PANE=pane))
            self.addCleanup(proc.wait, 3)
            self.addCleanup(proc.kill)
            for _ in range(100):
                if server.exists() and query(server, "tabpagenr()") == "2":
                    break
                time.sleep(.03)
            else:
                self.fail("Neovim did not open its second tab")
            with registry.open("a") as stream:
                stream.write(f"{server}\n")

        def lookup(path):
            return subprocess.run(["nvim", "-u", "NONE", "-i", "NONE", "-l", HELPER, path],
                                  env=env, text=True, capture_output=True, timeout=4)

        other = root / "main.tex"
        other.touch()
        self.assertEqual(lookup(other).returncode, 1)
        alias = root / "link.tex"
        alias.symlink_to(source)
        for path in (alias, source):
            result = lookup(path)
            self.assertEqual(result.returncode, 0, result.stderr)
            self.assertEqual(result.stdout.strip(), "202")
            output = b""
            while b"SIOYEK_SOURCE_JUMP=" not in output and select.select([master], [], [], 1)[0]:
                output += os.read(master, 8192)
            self.assertIn(b"SIOYEK_SOURCE_JUMP=", output)
            self.assertEqual(query(server, "expand('%:p')"), str(source))
            self.assertEqual(query(server, "line('.')"), "2")
            self.assertEqual(query(server, "b:starts"), "1")
            self.assertEqual(query(server, "b:bang"), "1")
            self.assertEqual(query(server, "b:opts"), "-g -synctex=1")
            self.assertEqual(query(root / "101", "tabpagenr()"), "2")

        for starts, ext in enumerate(("synctex", "synctex.gz"), 2):
            query(server, f"""execute("let b:running = 0 | let b:map = '{ext}'")""")
            self.assertEqual(lookup(source).returncode, 0)
            self.assertEqual(query(server, "b:starts"), str(starts))
            self.assertEqual(query(server, "empty(b:opts)"), "1")


if __name__ == "__main__":
    unittest.main()
