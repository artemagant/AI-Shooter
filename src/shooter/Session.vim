let SessionLoad = 1
let s:so_save = &g:so | let s:siso_save = &g:siso | setg so=0 siso=0 | setl so=-1 siso=-1
let v:this_session=expand("<sfile>:p")
doautoall SessionLoadPre
silent only
silent tabonly
cd ~/Desktop/Code/Python/AIJorney/Shooter
if expand('%') == '' && !&modified && line('$') <= 1 && getline(1) == ''
  let s:wipebuf = bufnr('%')
endif
let s:shortmess_save = &shortmess
set shortmess+=aoO
badd +28 src/shooter/player_like.py
badd +35 src/shooter/player.py
badd +60 src/shooter/__init__.py
badd +1 src/shooter/__pycache___hidden_message
badd +17 src/shooter/bullet.py
badd +23 src/shooter/entity.py
badd +23 README.md
badd +1 src/shooter/__pycache__/__init__.cpython-314.pyc
badd +10 src/shooter/map_load.py
argglobal
%argdel
$argadd src/shooter/
set stal=2
tabnew +setlocal\ bufhidden=wipe
tabrewind
tcd ~/Desktop/Code/Python/AIJorney/Shooter/src/shooter
edit ~/Desktop/Code/Python/AIJorney/Shooter/src/shooter/entity.py
let s:save_splitbelow = &splitbelow
let s:save_splitright = &splitright
set splitbelow splitright
wincmd _ | wincmd |
vsplit
1wincmd h
wincmd w
let &splitbelow = s:save_splitbelow
let &splitright = s:save_splitright
wincmd t
let s:save_winminheight = &winminheight
let s:save_winminwidth = &winminwidth
set winminheight=0
set winheight=1
set winminwidth=0
set winwidth=1
exe 'vert 1resize ' . ((&columns * 40 + 83) / 167)
exe 'vert 2resize ' . ((&columns * 126 + 83) / 167)
argglobal
enew
file ~/Desktop/Code/Python/AIJorney/Shooter/neo-tree\ filesystem\ \[1]
setlocal foldmethod=manual
setlocal foldexpr=0
setlocal foldmarker={{{,}}}
setlocal foldignore=#
setlocal foldlevel=0
setlocal foldminlines=1
setlocal foldnestmax=20
setlocal foldenable
wincmd w
argglobal
balt ~/Desktop/Code/Python/AIJorney/Shooter/src/shooter/map_load.py
setlocal foldmethod=manual
setlocal foldexpr=0
setlocal foldmarker={{{,}}}
setlocal foldignore=#
setlocal foldlevel=0
setlocal foldminlines=1
setlocal foldnestmax=20
setlocal foldenable
silent! normal! zE
let &fdl = &fdl
let s:l = 23 - ((22 * winheight(0) + 25) / 50)
if s:l < 1 | let s:l = 1 | endif
keepjumps exe s:l
normal! zt
keepjumps 23
normal! 012|
wincmd w
2wincmd w
exe 'vert 1resize ' . ((&columns * 40 + 83) / 167)
exe 'vert 2resize ' . ((&columns * 126 + 83) / 167)
tabnext
tcd ~/Desktop/Code/Python/AIJorney/Shooter
edit ~/Desktop/Code/Python/AIJorney/Shooter/README.md
argglobal
balt ~/Desktop/Code/Python/AIJorney/Shooter/src/shooter/__init__.py
setlocal foldmethod=manual
setlocal foldexpr=0
setlocal foldmarker={{{,}}}
setlocal foldignore=#
setlocal foldlevel=0
setlocal foldminlines=1
setlocal foldnestmax=20
setlocal foldenable
silent! normal! zE
let &fdl = &fdl
let s:l = 19 - ((18 * winheight(0) + 23) / 47)
if s:l < 1 | let s:l = 1 | endif
keepjumps exe s:l
normal! zt
keepjumps 19
normal! 015|
tabnext 1
set stal=1
if exists('s:wipebuf') && len(win_findbuf(s:wipebuf)) == 0 && getbufvar(s:wipebuf, '&buftype') isnot# 'terminal'
  silent exe 'bwipe ' . s:wipebuf
endif
unlet! s:wipebuf
set winheight=1 winwidth=20
let &shortmess = s:shortmess_save
let &winminheight = s:save_winminheight
let &winminwidth = s:save_winminwidth
let s:sx = expand("<sfile>:p:r")."x.vim"
if filereadable(s:sx)
  exe "source " . fnameescape(s:sx)
endif
let &g:so = s:so_save | let &g:siso = s:siso_save
set hlsearch
nohlsearch
doautoall SessionLoadPost
unlet SessionLoad
" vim: set ft=vim :
