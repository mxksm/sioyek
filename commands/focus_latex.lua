-- Run with nvim -l. VimTeX keeps the same server list for inverse search.
local cache = vim.env.XDG_CACHE_HOME
if not cache or cache == "" then cache = vim.env.HOME .. "/.cache" end
local registry = cache .. "/vimtex/nvim_servernames.log"
local source = vim.uv.fs_realpath(arg[1])
if not source or vim.fn.filereadable(registry) == 0 then os.exit(1) end

-- Pass the source as RPC data. Only a live terminal editor displaying this
-- exact file should claim it, including a window on another Neovim tab page.
local focus = [[
  local source = ...
  local pane = vim.env.WEZTERM_PANE
  if not pane or not pane:match("^%d+$") or #vim.api.nvim_list_uis() == 0 then return end
  for _, win in ipairs(vim.api.nvim_list_wins()) do
    local buf = vim.api.nvim_win_get_buf(win)
    if vim.bo[buf].buftype == "" and vim.uv.fs_realpath(vim.api.nvim_buf_get_name(buf)) == source then
      if win ~= vim.api.nvim_get_current_win() then vim.api.nvim_set_current_win(win) end
      local token = vim.base64.encode(tostring(vim.uv.hrtime()))
      local event = "\027]1337;SetUserVar=SIOYEK_SOURCE_JUMP=" .. token .. "\007"
      if vim.api.nvim_ui_send then vim.api.nvim_ui_send(event) else vim.api.nvim_chan_send(2, event) end
      -- VimtexCompile toggles a running compiler. Keep the pane even if startup fails.
      if vim.fn.exists(":VimtexCompile") == 2 then
        local ok, err = pcall(function()
          if vim.fn.eval("exists('b:vimtex.compiler') && !b:vimtex.compiler.is_running()") == 1 then
            -- latexmk can consider a PDF current even when its SyncTeX file is gone.
            local missing_map = vim.fn.eval(
              "get(b:vimtex.compiler, 'name', '') ==# 'latexmk'"
              .. " && empty(b:vimtex.compiler.get_file('synctex.gz'))"
              .. " && empty(b:vimtex.compiler.get_file('synctex'))"
            ) == 1
            vim.cmd(missing_map and "VimtexCompile! -g -synctex=1" or "VimtexCompile!")
          end
        end)
        if not ok then vim.notify(tostring(err), vim.log.levels.ERROR) end
      end
      return pane
    end
  end
]]

for _, server in ipairs(vim.fn.readfile(registry)) do
  local stat = vim.uv.fs_stat(server)
  if stat and stat.type == "socket" and stat.uid == vim.uv.getuid() then
    local ok, channel = pcall(vim.fn.sockconnect, "pipe", server, { rpc = true })
    if ok and channel > 0 then
      local replied, pane = pcall(vim.rpcrequest, channel, "nvim_exec_lua", focus, { source })
      pcall(vim.fn.chanclose, channel)
      if replied and type(pane) == "string" and pane:match("^%d+$") then
        io.stdout:write(pane, "\n")
        return
      end
    end
  end
end
os.exit(1)
