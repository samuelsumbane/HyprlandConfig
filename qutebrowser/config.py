# ~/.config/qutebrowser/co	nfig.py
# Config keyboard-first, tema escuro (Kanagawa-like), tabs verticais.

config.load_autoconfig(False)  # não misturar com settings feitas via GUI

# ---------------------------------------------------------------------------
# PALETA DE CORES (Kanagawa)
# ---------------------------------------------------------------------------
bg0 = '#1f1f28'
bg1 = '#16161d'
bg2 = '#2d4f67'
fg0 = '#dcd7ba'
fg1 = '#c8c093'
red = '#c34043'
green = '#76946a'
yellow = '#e6c384'
blue = '#7e9cd8'

# ---------------------------------------------------------------------------
# FONTES
# ---------------------------------------------------------------------------
c.fonts.default_family = 'JetBrainsMono Nerd Font'
c.fonts.default_size = '11pt'
c.fonts.completion.entry = '11pt JetBrainsMono Nerd Font'
c.fonts.statusbar = '10pt JetBrainsMono Nerd Font'
c.fonts.tabs.selected = '10pt JetBrainsMono Nerd Font'
c.fonts.tabs.unselected = '10pt JetBrainsMono Nerd Font'
c.fonts.hints = 'bold 11pt JetBrainsMono Nerd Font'

# ---------------------------------------------------------------------------
# CORES — completion (menu de comandos/URLs)
# ---------------------------------------------------------------------------
c.colors.completion.fg = fg0
c.colors.completion.odd.bg = bg0
c.colors.completion.even.bg = bg1
c.colors.completion.category.fg = yellow
c.colors.completion.category.bg = bg1
c.colors.completion.category.border.top = bg1
c.colors.completion.category.border.bottom = bg1
c.colors.completion.item.selected.fg = fg0
c.colors.completion.item.selected.bg = bg2
c.colors.completion.item.selected.match.fg = yellow
c.colors.completion.match.fg = blue
c.colors.completion.scrollbar.bg = bg0
c.colors.completion.scrollbar.fg = fg0

# ---------------------------------------------------------------------------
# CORES — statusbar (muda de cor por modo: útil para saberes onde estás)
# ---------------------------------------------------------------------------
c.colors.statusbar.normal.bg = bg0
c.colors.statusbar.normal.fg = fg1
c.colors.statusbar.insert.bg = green
c.colors.statusbar.insert.fg = bg0
c.colors.statusbar.command.bg = bg2
c.colors.statusbar.command.fg = fg0
c.colors.statusbar.caret.bg = red
c.colors.statusbar.caret.fg = bg0
c.colors.statusbar.caret.selection.bg = yellow
c.colors.statusbar.url.fg = fg0
c.colors.statusbar.url.success.https.fg = green
c.colors.statusbar.url.error.fg = red
c.colors.statusbar.progress.bg = blue  # barra de carregamento visível sobre bg escuro

# ---------------------------------------------------------------------------
# CORES — tabs
# ---------------------------------------------------------------------------
c.colors.tabs.bar.bg = bg0
c.colors.tabs.odd.bg = bg0
c.colors.tabs.even.bg = bg0
c.colors.tabs.odd.fg = fg1
c.colors.tabs.even.fg = fg1
c.colors.tabs.selected.odd.bg = bg2
c.colors.tabs.selected.even.bg = bg2
c.colors.tabs.selected.odd.fg = fg0
c.colors.tabs.selected.even.fg = fg0
c.colors.tabs.indicator.start = blue
c.colors.tabs.indicator.stop = green

# ---------------------------------------------------------------------------
# CORES — hints
# ---------------------------------------------------------------------------
c.colors.hints.bg = '#161616'
c.colors.hints.fg = '#306eb8'
c.colors.hints.match.fg = '#c34043'
c.hints.border = '0px'

# ---------------------------------------------------------------------------
# LAYOUT — tabs verticais estilo sidebar, minimalista
# ---------------------------------------------------------------------------
c.tabs.position = 'left'
c.tabs.width = '15%'
c.tabs.show = 'multiple'          # esconde a barra se só houver 1 tab
c.tabs.favicons.show = 'always'
c.tabs.title.format = ''
c.tabs.indicator.width = 2

c.statusbar.show = 'always'      # statusbar só aparece em modo comando/insert/caret
c.scrolling.bar = 'never'
c.window.hide_decoration = True   # sem título/borda do WM (bom para Hyprland tiling)

# ---------------------------------------------------------------------------
# COMPORTAMENTO GERAL
# ---------------------------------------------------------------------------
c.tabs.new_position.related = 'next'
c.tabs.new_position.unrelated = 'last'
c.tabs.last_close = 'close'

c.url.default_page = 'about:blank'
c.url.start_pages = 'about:blank'
# nota: about:blank é branco por definição do próprio navegador (não é
# possível estilizar via c.colors.*, pois não é UI do qutebrowser, é conteúdo
# de página). Se quiseres um fundo escuro ao abrir sem tab, ativa dark mode
# abaixo — isso também força about:blank a ficar escuro.

c.editor.command = ['alacritty', '-e', 'nvim', '{file}']  # ajusta ao teu terminal
c.downloads.location.directory = '~/Downloads'
c.downloads.remove_finished = 5000  # limpa downloads concluídos após 5s

# Adblock (host-based, nativo do qutebrowser)
c.content.blocking.method = 'both'
c.content.blocking.adblock.lists = [
    'https://easylist.to/easylist/easylist.txt',
    'https://easylist.to/easylist/easyprivacy.txt',
]

# ---------------------------------------------------------------------------
# HINTS — chars na home row, mais rápido de acertar
# ---------------------------------------------------------------------------
c.hints.chars = 'arstneiodh'
c.hints.uppercase = False

# ---------------------------------------------------------------------------
# SEARCH ENGINES — abre com ':open <engine> <query>' ou 'o <engine> query'
# ---------------------------------------------------------------------------
c.url.searchengines = {
    'DEFAULT': 'https://www.google.com/search?q={}',
    'g': 'https://www.google.com/search?q={}',
    'yt': 'https://www.youtube.com/results?search_query={}',
    'gh': 'https://github.com/search?q={}',
    'wiki': 'https://en.wikipedia.org/w/index.php?search={}',
    'kt': 'https://kotlinlang.org/docs/{}.html',
}

# ---------------------------------------------------------------------------
# KEYBINDS — estilo Vimium-C, keyboard-only
# ---------------------------------------------------------------------------

# limpar binds default que não uses e reconstruir do zero é opcional;
# aqui só adiciono/sobrescrevo o que interessa.

# Navegação de tabs tipo Vim (J/K já é default para prev/next, reforçando):
config.bind('J', 'tab-prev')
config.bind('K', 'tab-next')
config.bind('<Ctrl-j>', 'tab-move -')
config.bind('<Ctrl-k>', 'tab-move +')

# Abrir/pesquisar rápido
config.bind('o', 'set-cmd-text -s :open')
config.bind('O', 'set-cmd-text -s :open -t')     # novo tab
config.bind('go', 'set-cmd-text :open {url:pretty}')  # editar URL atual

# Yank/copy rápidos
config.bind('yy', 'yank')
config.bind('yt', 'yank title')
config.bind('ym', 'yank markdown')

# Marks estilo Vim (m + letra grava, ` + letra vai)
# (já é default, mas fica documentado)

# Undo tab fechado
config.bind('u', 'undo')
config.bind('U', 'undo --window')

# Scroll estilo Vim já é default (h/j/k/l), reforçar half-page:
config.bind('<Ctrl-d>', 'scroll-page 0 0.5')
config.bind('<Ctrl-u>', 'scroll-page 0 -0.5')

# Zoom rápido
config.bind('+', 'zoom-in')
config.bind('-', 'zoom-out')
config.bind('=', 'zoom')

# Aditional
config.unbind('d')
config.bind('x', 'tab-close')

# Passwords / dados de formulário (requer userscript qute-pass ou similar)
# config.bind(',p', 'spawn --userscript qute-pass')

# Abrir link em mpv (vídeos) — útil para YouTube/streams
config.bind(',m', 'hint links spawn mpv {hint-url}')
config.bind(',M', 'spawn mpv {url}')

# Modo caret: entrar já em modo de seleção
config.bind('v', 'enter-mode caret')

# Reader mode simples: forçar leitura sem JS (bom para artigos)
config.bind(',r', 'reader')

# Devtools rápido
config.bind('<F12>', 'devtools')

# Recarregar config sem reiniciar
config.bind(',c', 'config-source')

# ---------------------------------------------------------------------------
# DARK MODE — isto sim escurece o CONTEÚDO das páginas (sites brancos ficam
# escuros). c.colors.* acima só afeta a UI do qutebrowser (tabs, statusbar).
# São dois sistemas separados.
# ---------------------------------------------------------------------------
c.colors.webpage.darkmode.enabled = True
c.colors.webpage.darkmode.algorithm = 'lightness-cielab'  # boa relação contraste/cor
c.colors.webpage.preferred_color_scheme = 'dark'  # avisa sites com prefers-color-scheme

# ---------------------------------------------------------------------------
# JS / PRIVACIDADE
# ---------------------------------------------------------------------------
c.content.javascript.enabled = True
c.content.cookies.accept = 'no-3rdparty'
c.content.notifications.enabled = False
c.content.autoplay = False
