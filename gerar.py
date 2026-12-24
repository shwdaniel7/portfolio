"""Gera index.html (português) e en/index.html (inglês).

Para mudar um texto, edite aqui e rode: python gerar.py
"""
import re
from pathlib import Path

RAIZ = Path(__file__).parent
SITE = "https://shwdaniel7.github.io/portfolio/"
GH = "https://github.com/shwdaniel7"
LINKEDIN = "https://www.linkedin.com/in/daniel-silva-santos-b85012305/"
EMAIL = "oficialdansilva@gmail.com"

# ---------- desenhos (traços de caneta) ----------

ROSTO = [
    "M220,775 Q160,750 108,680 L197,660 Q240,590 262,518 Q200,530 138,565 Q190,450 340,385 L230,355 Q350,290 525,312 L445,247 Q600,235 752,293 L720,197 Q900,310 910,425 Q990,410 1068,428 L990,540 Q1080,565 1160,628 L1040,665 Q1085,750 1092,842 L982,795 L952,912 L928,835 L810,900 L895,762",
    "M975,868 L1015,902",
    "M320,557 Q250,650 228,712 L388,667 L357,745 L385,735 Q480,610 605,558 L562,723 L770,655 L803,608 Q825,690 870,745",
    "M770,655 Q745,740 722,875", "M382,735 Q400,810 432,865", "M385,730 L540,752", "M487,755 L489,842", "M660,773 L880,787",
    "M265,750 L208,842 L327,812 L303,918 L370,857 Q395,920 625,980 Q690,975 795,932 L758,1018 L830,968 L922,1000 L907,915",
]
FONE = [
    "M32,214 Q26,112 124,106 Q218,108 216,206", "M22,210 L48,204 L54,262 L28,266 Z", "M202,204 L228,206 L226,262 L200,260 Z",
    "M40,268 Q44,340 96,344 Q150,346 142,384 L146,420",
    "M176,66 L176,28 L206,20 L206,58", "M176,66 Q162,60 160,72 Q168,82 176,66", "M206,58 Q192,52 190,64 Q198,74 206,58",
]
CAPAS = {
    "ds-001": [
        "M92,62 L208,58 L212,92 L88,95 Z", "M100,96 Q98,118 66,134 Q48,150 52,190 L56,322 Q60,346 90,346 L214,343 Q244,340 243,314 L247,176 Q246,142 224,130 Q202,116 202,94",
        "M92,206 L150,180 L208,204 L206,284 L148,312 L93,284 Z", "M92,206 L149,232 L208,204", "M149,232 L148,312",
        "M104,232 L122,252", "M123,230 L104,254", "M172,240 L190,232", "M170,277 L178,262 L184,274 L191,257 L198,268"],
    "flcl": [
        "M38,196 L42,338 L262,332 L258,190 L140,194 L122,168 L44,172 Z", "M40,226 L259,220",
        "M150,190 L196,52", "M172,192 L216,60", "M196,52 L186,22 L238,34 L216,60", "M188,28 L170,20", "M182,42 L162,36", "M234,44 L252,50", "M228,58 L246,66",
        "M184,92 L204,98", "M173,124 L193,130", "M163,154 L183,160", "M150,244 L128,282 L158,276 L140,314"],
    "osaka": [
        "M34,122 L264,116 L268,318 L38,324 Z", "M56,144 L206,140 L209,298 L58,302 Z", "M150,116 L104,44", "M152,116 L214,38", "M66,326 L58,352", "M238,322 L246,350",
        "M228,152 Q246,146 246,162 Q242,178 228,170 Q220,160 228,152", "M224,204 L250,203", "M224,222 L250,221", "M224,240 L250,239",
        "M80,228 Q82,192 118,192 Q154,194 152,230 Q148,262 114,262 Q80,260 80,228", "M146,206 L192,166", "M100,226 Q104,212 118,213 Q134,216 130,232 Q120,246 106,240 Q98,236 100,226"],
    "teto": [
        "M34,118 Q40,84 84,74 Q150,58 216,66 Q262,72 270,98 Q268,128 222,136 Q150,146 84,144 Q42,142 34,118", "M92,90 L112,124", "M140,82 L160,118", "M188,82 L208,116",
        "M22,176 L98,168 Q108,186 30,206 L94,200 Q102,218 38,238 L88,232 Q96,248 46,268 L80,263 Q86,278 54,296 L72,293 L62,326",
        "M206,168 L282,176 Q274,206 210,200 Q202,218 266,238 L216,232 Q208,248 258,268 L224,263 Q218,278 250,296 L232,293 L242,326",
        "M128,204 L129,238", "M176,204 L175,238", "M130,272 Q152,286 176,270 Q172,306 152,306 Q134,304 130,272"],
    "preventcar": [
        "M34,300 L30,252 Q34,236 74,230 L104,190 Q108,182 124,182 L196,180 Q210,180 216,190 L238,226 Q268,232 270,250 L268,296 L240,298", "M202,300 L112,302", "M74,302 L34,300",
        "M76,300 Q76,274 96,275 Q116,278 112,302 Q108,322 92,322 Q76,318 76,300", "M202,298 Q202,273 222,274 Q242,277 239,300 Q234,320 218,320 Q202,316 202,298",
        "M100,226 L118,198 L148,197 L149,225 Z", "M166,224 L165,196 L194,196 L212,223 Z",
        "M150,150 L148,60", "M42,128 Q58,58 148,56 Q240,56 262,122 Q240,104 214,124 Q190,102 150,124 Q112,104 90,127 Q62,108 42,128",
        "M60,24 L52,42", "M112,14 L104,32", "M192,14 L184,32", "M248,34 L240,52"],
    "keeper": [
        "M66,96 L236,90 L240,216 L70,222 Z", "M84,112 L220,108 L223,200 L87,205 Z", "M68,226 L36,282 L274,274 L242,220", "M124,262 L186,260",
        "M240,150 Q284,164 268,204 Q256,236 214,262", "M212,262 L236,286 L206,350 L150,334 L176,272 Z", "M204,282 Q212,280 212,288 Q206,294 202,288 Z", "M178,306 L204,314", "M172,322 L192,328"],
    "cerberus": [
        "M112,170 L104,92 L132,120 L170,118 L198,88 L194,168 L176,206 L152,216 L130,206 Z", "M134,150 L144,156", "M176,148 L166,156", "M144,184 L162,184 L153,194 Z",
        "M104,196 L64,172 L36,122 L34,196 L22,226 L44,244 L70,240 L96,254", "M56,204 L66,210", "M22,226 L36,226",
        "M200,192 L238,168 L268,116 L270,192 L284,222 L262,240 L236,238 L210,252", "M250,200 L240,207", "M284,222 L270,223",
        "M98,256 L82,346", "M210,254 L228,344", "M128,214 L140,252 L152,232 L166,252 L178,212", "M124,346 L126,300 L182,298 L186,344"],
}
LETRAS = {
    "A": ["M5,98 L32,4 L58,96", "M14,62 L54,58"], "B": ["M6,5 L9,96", "M6,6 Q56,2 50,28 Q46,46 10,48 Q62,50 58,76 Q52,98 9,95"],
    "C": ["M58,16 Q20,-6 8,46 Q4,100 58,86"], "D": ["M5,5 L8,95 Q70,80 62,45 Q50,5 3,8"], "E": ["M52,6 L8,8 L10,94 L56,90", "M9,50 L44,47"],
    "F": ["M9,96 L7,6 L54,5", "M8,50 L44,47"], "I": ["M8,4 L10,96"], "K": ["M8,4 L10,97", "M55,5 L10,54 L58,95"], "L": ["M8,4 L10,94 L54,89"],
    "N": ["M6,97 L8,6 L54,92 L56,3"], "O": ["M34,4 Q4,8 6,52 Q8,98 34,96 Q62,92 59,46 Q56,4 28,5"], "P": ["M9,97 L7,6 Q60,-2 56,30 Q52,54 9,54"],
    "R": ["M9,97 L7,6 Q60,-2 56,30 Q52,54 9,54", "M30,54 L58,96"], "S": ["M54,14 Q20,-6 10,24 Q10,44 34,50 Q60,58 54,80 Q40,102 6,86"], "T": ["M3,8 L60,5", "M31,7 L33,97"],
    "U": ["M7,4 Q4,96 32,96 Q60,94 56,3"], "V": ["M4,4 L31,96 L58,3"], "0": ["M32,5 Q8,10 9,52 Q10,97 32,95 Q56,92 54,46 Q52,4 28,6"], "1": ["M10,22 L28,4 L30,97"], "-": ["M8,52 L44,50"],
}
LARGURA = {"I": 34, "1": 48, "-": 62, " ": 40}


def caminhos(tracos):
    return "".join(f'<path pathLength="1" style="--i:{i}" d="{d}"/>' for i, d in enumerate(tracos))


def tremido(ident, miolo):
    """Três cópias do traço, cada uma torta de um jeito; o CSS alterna entre elas."""
    return f'<defs><g id="{ident}">{miolo}</g></defs>' + "".join(f'<g filter="url(#t{i})"><use href="#{ident}" class="q q{i}"/></g>' for i in range(3))


def letreiro(texto, classe=""):
    x, miolo = 6, ""
    for c in texto:
        if c != " ":
            miolo += f'<g transform="translate({x},0)">{caminhos(LETRAS[c])}</g>'
        x += LARGURA.get(c, 72)
    return f'<svg class="letreiro {classe}" viewBox="-6 -8 {x} 118" aria-hidden="true"><g class="traco" stroke-width="10">{miolo}</g></svg>'


def rosto(ident, classe):
    return f'<svg class="{classe}" viewBox="0 0 330 270" aria-hidden="true">{tremido(ident, f"<g class=traco stroke-width=30 transform=\'translate(-20,-48) scale(.293)\'>{caminhos(ROSTO)}</g>")}</svg>'


def capa(cd):
    letras = "".join(f'<text x="43" y="{58 + i * 37}" font-size="32" text-anchor="middle">{c}</text>' for i, c in enumerate(cd["jp"]))
    return f'''<svg class="capa" viewBox="0 0 388 400" aria-hidden="true"><rect width="388" height="400" fill="{cd["cor"]}"/>{tremido("arte-" + cd["id"], f'<g class="traco" stroke-width="9" transform="translate(88,0)">{caminhos(CAPAS[cd["id"]])}</g>')}<rect width="86" height="400" fill="#fff"/><path d="M86,0V400" stroke="#000" stroke-opacity=".3"/><g fill="#000">{letras}<text transform="translate(34,384) rotate(-90)" font-size="15">{cd.get("obi", cd["nome"])}</text><text transform="translate(60,384) rotate(-90)" font-size="15">{cd["cat"]}</text></g></svg>'''


# ---------- textos ----------
# Todo texto é um par (português, inglês).

T = {
    "titulo": ("Daniel Santos, desenvolvedor", "Daniel Santos, developer"),
    "descricao": ("Sete projetos de Daniel Santos, cada um num CD: sistemas web, ferramentas de segurança, automação e tradução de jogo.", "Seven projects by Daniel Santos, each one on a CD: web systems, security tools, automation and a game translation."),
    "pular": ("Ir para os projetos", "Skip to the projects"),
    "intro1": ("Estudo desenvolvimento de sistemas e faço estágio em suporte de TI, em São Paulo.", "I study systems development and work as an IT support intern in São Paulo, Brazil."),
    "intro2": ("Procuro uma vaga de desenvolvimento, estágio ou júnior.", "I'm looking for a developer job, as an intern or a junior."),
    "puxe": ("Puxe um CD para ver o projeto.", "Pull out a CD to see the project."),
    "lista": ("LISTA", "LIST"), "lista_nome": ("Lista de projetos", "Project list"),
    "guardar": ("Voltar para a estante", "Back to the shelf"),
    "contato": ("CONTATO", "CONTACT"), "contato_nome": ("Contato", "Contact"),
    "contato_txt": ("Vaga, projeto ou dúvida sobre algum dos CDs: me escreve.", "A job, a project, or a question about one of the CDs: write to me."),
    "outros": ("Outros CDs", "Other CDs"), "sobre": ("Sobre mim", "About me"),
}
FAIXAS = [
    (("estudando", "studying"), ("desenvolvimento de sistemas", "systems development")),
    (("trabalhando", "working"), ("estágio em suporte de TI", "IT support intern")),
    (("programando em", "writing"), ("Python, JavaScript, TypeScript, SQL", "Python, JavaScript, TypeScript, SQL")),
    (("no dia a dia", "day to day"), ("Git, testes automatizados, GitHub Actions, SQLite", "Git, automated tests, GitHub Actions, SQLite")),
    (("rodando", "running"), ("NixOS + niri num ThinkPad X230 de 2012", "NixOS + niri on a 2012 ThinkPad X230")),
    (("mirando em", "aiming for"), ("pentest", "pentesting")),
    (("ouvindo", "listening"), ("mofd, Panchiko, SAMURAI, Shihoko Hirata", "mofd, Panchiko, SAMURAI, Shihoko Hirata")),
]
CDS = [
    dict(id="preventcar", cat="PC-005", nome="PreventCar", letreiro="PREVENTCAR", jp="予防整備", cor="#7d97ff", ano="2026",
         frase=("Protótipo de um sistema que avisa quando o carro precisa de revisão. Trabalho de graduação, em equipe de 3.", "Prototype of a system that tells you when your car needs a checkup. Graduation project, team of 3."),
         feito="HTML, CSS, JavaScript",
         itens=[
             (("Problema", "Problem"), ("Motoristas e frotas controlam a manutenção em planilha, papel ou de cabeça, e esquecem revisões.", "Drivers and fleets track maintenance in spreadsheets, on paper or from memory, and miss checkups.")),
             (("Minha parte", "My part"), ("O modelo do banco (MER) e o dicionário de dados. As telas de cadastro, dashboard, agendamentos e histórico, com a versão para celular. Também revisei os requisitos e publiquei o protótipo no GitHub Pages.", "The database model (ERD) and data dictionary. The registration, dashboard, scheduling and history screens, including the mobile version. I also reviewed the requirements and published the prototype on GitHub Pages.")),
             (("Entregue", "Delivered"), ("13 casos de uso, um modelo com 18 entidades e um protótipo navegável.", "13 use cases, a model with 18 entities and a clickable prototype.")),
             (("O que falta", "What's missing"), ("É um protótipo: não tem backend nem banco rodando, então os alertas ainda não disparam de verdade.", "It's a prototype: there is no backend or live database, so the alerts don't really fire yet.")),
         ],
         figs=[("preventcar.webp", ("Página inicial do protótipo", "The prototype's landing page"))],
         links=[(("Abrir o protótipo", "Open the prototype"), "https://preventcar.github.io/PreventCar/"), (("Código no GitHub", "Code on GitHub"), "https://github.com/PreventCar/PreventCar")]),
    dict(id="keeper", cat="KP-006", nome="KEEPER", letreiro="KEEPER", jp="備品管理", cor="#ffe98a", ano="2026",
         frase=("Sistema web que mostra quem está com qual notebook, o que está atrasado e o que está no conserto.", "Web system that shows who has which laptop, what is overdue and what is being repaired."),
         feito="Node.js, SQLite, JavaScript",
         itens=[
             (("Problema", "Problem"), ("Planilha não diz quem está com o equipamento, o que atrasou nem o histórico de cada máquina.", "A spreadsheet doesn't tell you who has the equipment, what is late or the history of each machine.")),
             (("O que fiz", "What I built"), ("Servidor com node:http, API JSON, SQLite e interface em JavaScript puro, sem nenhuma dependência npm. Tem login, backup e restauração, relatórios e etiquetas com um gerador de QR Code que eu mesmo escrevi.", "A node:http server, a JSON API, SQLite and a plain JavaScript interface, with no npm dependencies. It has login, backup and restore, reports, and labels made with a QR Code generator I wrote myself.")),
             (("Regra que importa", "The rule that matters"), ("Empréstimo de vários itens é tudo ou nada. E um equipamento emprestado não entra em manutenção antes de ser devolvido.", "Lending several items is all or nothing. And a borrowed item can't go to repair before it is returned.")),
             (("Como testei", "How I tested it"), ("37 testes com node --test, incluindo um servidor HTTP de verdade, autenticação, CSRF e backup.", "37 tests with node --test, including a real HTTP server, authentication, CSRF and backup.")),
             (("O que falta", "What's missing"), ("Só existe um administrador, sem segundo fator e sem backup fora da máquina.", "There is a single administrator, no second factor and no off-machine backup.")),
         ],
         figs=[("keeper.webp", ("Visão geral, com dados de demonstração", "Overview, with demo data")), ("keeper-inventario.webp", ("Inventário com busca e filtros", "Inventory with search and filters"))],
         links=[(("Código no GitHub", "Code on GitHub"), GH + "/keeper")]),
    dict(id="cerberus", cat="CB-007", nome="CERBERUS", letreiro="CERBERUS", jp="地獄の番犬", cor="#ff8a3d", ano="2026",
         frase=("Examina um arquivo suspeito sem abrir e dá uma nota de risco, mostrando de onde ela veio.", "Examines a suspicious file without running it and gives it a risk score, showing where the score came from."),
         feito="Python, Tkinter, SQLite, YARA",
         itens=[
             (("Problema", "Problem"), ("Checar um arquivo suspeito pede várias ferramentas: hash, reputação, tipo real, strings, empacotamento.", "Checking a suspicious file takes several tools: hash, reputation, real type, strings, packing.")),
             (("O que fiz", "What I built"), ("Um programa que junta essas checagens numa nota de 0 a 100, com interface gráfica e linha de comando. Pastas inteiras são analisadas em paralelo, com cache em SQLite.", "A program that joins those checks into a score from 0 to 100, with a graphical interface and a command line. Whole folders are scanned in parallel, with an SQLite cache.")),
             (("Como testei", "How I tested it"), ("171 testes, com CI em Linux e Windows. A busca de strings num arquivo de 20 MB caiu de 0,4022 s para 0,0301 s, com a mesma quantidade de alertas.", "171 tests, with CI on Linux and Windows. String matching on a 20 MB file went from 0.4022 s to 0.0301 s, with the same number of alerts.")),
             (("Cuidados", "Precautions"), ("O arquivo nunca é executado. Há limite de tamanho, e os relatórios são protegidos contra HTML e CSV maliciosos.", "The file is never executed. There is a size limit, and reports are protected against malicious HTML and CSV.")),
             (("O que falta", "What's missing"), ("É só análise estática: não substitui antivírus nem sandbox.", "It is static analysis only: it doesn't replace an antivirus or a sandbox.")),
         ],
         figs=[("cerberus.webp", ("Relatório do cmd.exe do Windows: arquivo legítimo, com risco moderado pelas strings que contém", "Report for Windows' own cmd.exe: a legitimate file, moderate risk because of the strings in it"))],
         links=[(("Código no GitHub", "Code on GitHub"), GH + "/CERBERUS")]),
    dict(id="ds-001", cat="DS-001", nome="DS-001", obi="fake mod loader", letreiro="DS-001", jp="偽物のMOD", cor="#57d163", ano="2026",
         frase=("Um desconhecido me mandou um mod de Minecraft no Discord. Era malware, e eu desmontei.", "A stranger sent me a Minecraft mod on Discord. It was malware, so I took it apart."),
         feito="Java, engenharia reversa, YARA", feito_en="Java, reverse engineering, YARA",
         itens=[
             (("O caso", "The case"), ("A pessoa conversou comigo por três dias sobre Minecraft e depois me chamou para um servidor que \"exigia\" um mod próprio.", "They talked to me about Minecraft for three days, then invited me to a server that \"required\" a custom mod.")),
             (("O que fiz", "What I did"), ("Analisei o .jar sem executar. Achei o programa escondido e cifrado com AES, os indicadores de comprometimento e as técnicas do MITRE ATT&CK. Escrevi uma regra YARA de exemplo e publiquei tudo em português e inglês.", "I analyzed the .jar without running it. I found the hidden, AES-encrypted program, the indicators of compromise and the MITRE ATT&CK techniques. I wrote an example YARA rule and published everything in Portuguese and English.")),
             (("Fato ou hipótese", "Fact or guess"), ("Cada afirmação aponta para uma evidência. O que não consegui provar está marcado como hipótese.", "Every claim points to evidence. What I couldn't prove is marked as a hypothesis.")),
             (("O que falta", "What's missing"), ("Nunca executei nem analisei o segundo estágio, então não afirmo o que ele faz.", "I never ran or analyzed the second stage, so I don't claim to know what it does.")),
         ],
         passos=[("shadowvale.jar", ("chega pelo Discord como mod", "arrives on Discord as a mod")), ("p.bin", ("programa cifrado, 5,99 MB, aberto na memória", "encrypted program, 5.99 MB, unlocked in memory")), (".mc-cache\\javaw.exe", ("gravado numa pasta oculta, com nome de Java", "written to a hidden folder, named like Java")), ("powershell -Verb RunAs", ("abre escondido e pede administrador", "opens hidden and asks for admin")), ("?", ("daqui em diante, não analisei", "from here on, not analyzed"))],
         figs=[], links=[(("Ler a investigação", "Read the investigation"), GH.replace("github.com/shwdaniel7", "shwdaniel7.github.io") + "/minecraft-mod-java-loader-analysis/"), (("Artigo no Medium (em inglês)", "Medium article"), "https://shwdaniel.medium.com/i-almost-installed-a-minecraft-mod-it-was-a-malware-loader-e07756e2d4cf"), (("Dossiê no GitHub", "Case files on GitHub"), GH + "/minecraft-mod-java-loader-analysis")]),
    dict(id="flcl", cat="FL-002", nome="FLCL File Organizer", letreiro="FLCL", jp="フォルダ整理", cor="#ffd21f", ano="2025",
         frase=("Organiza as pastas do Windows por tipo de arquivo. Mostra o plano antes e dá para desfazer.", "Sorts Windows folders by file type. Shows the plan first, and you can undo it."),
         feito="Python, CustomTkinter, Watchdog",
         itens=[
             (("Problema", "Problem"), ("Organizador simples move tudo sem avisar, sobrescreve arquivos e pega downloads pela metade.", "Simple organizers move everything without warning, overwrite files and grab half-finished downloads.")),
             (("O que fiz", "What I built"), ("Um programa que mostra o plano inteiro antes de mexer em qualquer coisa. Se o nome já existe, ganha um número em vez de sobrescrever. Se o arquivo ainda está baixando, ele espera.", "A program that shows the whole plan before touching anything. If a name is taken, the file gets a number instead of overwriting. If a file is still downloading, it waits.")),
             (("Como testei", "How I tested it"), ("118 testes, lint com Ruff e CI no Windows. O executável sai pronto do GitHub Actions.", "118 tests, linting with Ruff and CI on Windows. GitHub Actions builds the executable.")),
             (("O que falta", "What's missing"), ("Só funciona no Windows.", "It only works on Windows.")),
         ],
         figs=[("flcl.webp", ("O plano completo, antes de mover", "The full plan, before moving anything")), ("flcl-reports.webp", ("Relatório por categoria e espaço", "Report by category and space"))],
         links=[(("Baixar para Windows", "Download for Windows"), GH + "/FLCL-File-Organizer/releases/latest"), (("Código no GitHub", "Code on GitHub"), GH + "/FLCL-File-Organizer")]),
    dict(id="osaka", cat="OS-003", nome="Osaka Simulator Patch", letreiro="OSAKA", jp="通販生活", cor="#86cdf7", ano="2026",
         frase=("Traduzi um fan game japonês de 2003 para português e inglês, e consertei para rodar em PC atual.", "I translated a Japanese fan game from 2003 into English and Portuguese, and fixed it for current PCs."),
         feito="Python, engenharia reversa, GitHub Actions", feito_en="Python, reverse engineering, GitHub Actions",
         itens=[
             (("O jogo", "The game"), ("Você cuida do quarto da Osaka, de Azumanga Daioh, que compra tudo o que aparece na TV e nunca lê o manual.", "You look after the room of Osaka, from Azumanga Daioh, who buys whatever shows up on TV and never reads the manual.")),
             (("O que fiz", "What I did"), ("Abri os arquivos do jogo, que são cifrados com XOR, redesenhei as imagens com os 95 produtos traduzidos e corrigi o programa.", "I opened the game's XOR-encrypted files, redrew the images with all 95 products translated, and patched the program.")),
             (("O melhor bug", "The best bug"), ("O cabelo dela às vezes sumia em PC moderno, por causa de um único byte errado: o jogo não definia a transparência e usava o que estivesse na memória.", "Her hair sometimes vanished on modern PCs because of one wrong byte: the game never set the transparency and used whatever was in memory.")),
             (("O que falta", "What's missing"), ("As vozes e músicas continuam em japonês. Só testei no Windows 10, com placa AMD.", "Voices and songs are still in Japanese. I only tested it on Windows 10 with an AMD card.")),
         ],
         figs=[(("osaka-pt.webp", "osaka-en.webp"), ("A TV vendendo orelhas de macaco", "The TV selling an iron-rich frying pan"))],
         links=[(("Baixar o patch", "Download the patch"), GH + "/osaka-simulator-patch/releases/latest"), (("Código no GitHub", "Code on GitHub"), GH + "/osaka-simulator-patch")]),
    dict(id="teto", cat="TT-004", nome="Teto", obi="rice + code + tetoris", letreiro="TETO", jp="重音テト", cor="#ef3b52", ano="2026",
         frase=("Meu Linux, meu terminal e um Tetris, com a Kasane Teto morando nos três.", "My Linux, my terminal and a Tetris, with Kasane Teto living in all three."),
         feito="NixOS, Shell, TypeScript, C",
         itens=[
             (("teto-rice", "teto-rice"), ("A configuração do meu NixOS com niri, num ThinkPad X230 de 2012. Ela cumprimenta quando o terminal abre, com uma cara para cada hora do dia, avisa quando um comando demorado termina e fica tonta com a bateria abaixo de 15%.", "My NixOS and niri setup, on a 2012 ThinkPad X230. She greets you when the terminal opens, with a face for each time of day, tells you when a long command is done and gets dizzy below 15% battery.")),
             (("teto-code", "teto-code"), ("Um plugin que coloca ela em cima do prompt do Claude Code. Come pão enquanto um comando roda, leva susto quando algo falha e dorme se você sumir.", "A plugin that puts her above the Claude Code prompt. She eats bread while a command runs, gets a scare when something fails and falls asleep if you leave.")),
             (("tetoris", "tetoris"), ("Um Tetris para o terminal, feito em C sem nenhuma biblioteca, para combinar com o rice. Ela comemora quando você limpa quatro linhas e entra em pânico quando a pilha sobe.", "A Tetris for the terminal, written in C with no libraries, to go with the rice. She cheers when you clear four lines and panics when the stack gets high.")),
             (("Detalhe", "Detail"), ("O cursor do mouse é desenhado em arquivos de texto e montado pelo Nix.", "The mouse cursor is drawn in text files and built by Nix.")),
             (("Créditos", "Credits"), ("Os sprites do teto-code e do tetoris são do tetoOS, de saxxumm. A Teto é da TWINDRILL.", "The teto-code and tetoris sprites come from tetoOS, by saxxumm. Teto belongs to TWINDRILL.")),
         ],
         figs=[("teto-rice.webp", ("Meu desktop: clipe, cava e fastfetch", "My desktop: music video, cava and fastfetch")), ("teto-code.webp", ("Comendo pão enquanto o comando roda", "Eating bread while a command runs")), ("tetoris.webp", ("tetoris, no modo demonstração", "tetoris, in demo mode"))],
         links=[(("teto-rice no GitHub", "teto-rice on GitHub"), GH + "/teto-rice"), (("teto-code no GitHub", "teto-code on GitHub"), GH + "/teto-code"), (("tetoris no GitHub", "tetoris on GitHub"), GH + "/tetoris")]),
]


# ---------- página ----------

def pagina(n):
    """n = 0 português, 1 inglês."""
    from PIL import Image
    base = "" if n == 0 else "../"
    t = {k: v[n] for k, v in T.items()}
    esc = lambda s: s.replace("&", "&amp;").replace("<", "&lt;")
    feito = lambda cd: cd.get("feito_en", cd["feito"]) if n else cd["feito"]

    def lombada(cd):
        return f'<li><a href="#{cd["id"]}" style="--cor:{cd["cor"]}" data-frase="{esc(cd["frase"][n]).replace(chr(34), "&quot;")}"><span class="nome">{cd["nome"]}</span><span class="obi" aria-hidden="true"><span class="jp" lang="ja">{cd["jp"]}</span><span class="cat">{cd["cat"][:2]}<br>{cd["cat"][3:]}</span></span></a></li>'

    def linha(cd):
        return f'<li><a href="#{cd["id"]}" style="--cor:{cd["cor"]}"><strong>{cd["nome"]}</strong><span>{esc(cd["frase"][n])}</span><small>{feito(cd)}<br>{cd["ano"]}</small></a></li>'

    def figura(f):
        arq = f[0] if isinstance(f[0], str) else f[0][n]
        w, h = Image.open(RAIZ / "assets/projects" / arq).size
        return f'<figure><a href="{base}assets/projects/{arq}"><img src="{base}assets/projects/{arq}" width="{w}" height="{h}" loading="lazy" alt="{f[1][n]}"></a><figcaption>{f[1][n]}</figcaption></figure>'

    def disco(cd):
        itens = "".join(f"<div><dt>{a[n]}</dt><dd>{esc(b[n])}</dd></div>" for a, b in cd["itens"])
        passos = "<ol class=passos>" + "".join(f"<li><code>{a}</code><span>{b[n]}</span></li>" for a, b in cd["passos"]) + "</ol>" if "passos" in cd else ""
        links = "".join(f'<li><a href="{u}">{a[n]}</a></li>' for a, u in cd["links"])
        return f'''
<article class="cd" id="{cd["id"]}" style="--cor:{cd["cor"]}" aria-labelledby="h-{cd["id"]}">
  <div class="caixa"><svg class="disco" viewBox="0 0 400 400" aria-hidden="true"><circle cx="200" cy="200" r="196" fill="#e4e4e4"/><g fill="none" stroke="#b9b9b9"><circle cx="200" cy="200" r="186"/><circle cx="200" cy="200" r="150"/><circle cx="200" cy="200" r="112"/></g><path d="M200,200 L352,76 A196,196 0 0 1 378,118 Z M200,200 L48,324 A196,196 0 0 1 22,282 Z" fill="#fff"/><circle cx="200" cy="200" r="62" fill="{cd["cor"]}"/><circle cx="200" cy="200" r="26" fill="#000"/></svg>{capa(cd)}</div>
  <div class="encarte">
    <h2 id="h-{cd["id"]}" tabindex="-1"><span class="so-leitor">{cd["nome"]}</span>{letreiro(cd["letreiro"])}</h2>
    <p class="frase">{esc(cd["frase"][n])}</p>
    <p class="feito">{feito(cd)}, {cd["ano"]}</p>
    <ul class="links">{links}</ul>
    <dl>{itens}</dl>{passos}
    {"".join(map(figura, cd["figs"]))}
  </div>
</article>'''

    faixas = "".join(f"<div><dt>{a[n]}</dt><dd>{b[n]}</dd></div>" for a, b in FAIXAS)
    fone = f'<svg class="fone" viewBox="0 0 248 420" aria-hidden="true">{tremido("fone", f"<g class=traco stroke-width=30 transform=\'translate(14,120) scale(.17)\'>{caminhos(ROSTO)}</g><g class=traco stroke-width=8>{caminhos(FONE)}</g>")}</svg>'
    barras, x = "", 0
    for w in (3, 2, 5, 2, 3, 6, 2, 4, 2, 2, 5, 3, 2, 4, 3):
        barras += f"M{x},0h{w}v46h-{w}z"
        x += w + 3
    outra = f'<a class="idioma" href="{"en/" if n == 0 else "../"}" hreflang="{"en" if n == 0 else "pt-BR"}" lang="{"en" if n == 0 else "pt-BR"}">{"English" if n == 0 else "Português"}</a>'
    return f'''<!doctype html>
<html lang="{"pt-BR" if n == 0 else "en"}">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{t["titulo"]}</title>
<meta name="description" content="{t["descricao"]}">
<link rel="canonical" href="{SITE}{"" if n == 0 else "en/"}">
<link rel="alternate" hreflang="pt-BR" href="{SITE}">
<link rel="alternate" hreflang="en" href="{SITE}en/">
<meta property="og:type" content="website">
<meta property="og:url" content="{SITE}{"" if n == 0 else "en/"}">
<meta property="og:title" content="{t["titulo"]}">
<meta property="og:description" content="{t["descricao"]}">
<meta property="og:image" content="{SITE}assets/og.png">
<meta name="twitter:card" content="summary_large_image">
<meta name="theme-color" content="#000000">
<link rel="icon" href="{base}assets/favicon.svg" type="image/svg+xml">
<link rel="preload" href="{base}assets/fonts/m-plus-1p-800-latin.woff2" as="font" type="font/woff2" crossorigin>
<link rel="stylesheet" href="{base}css/style.css">
<script>document.documentElement.classList.add("js")</script>
<script src="{base}js/estante.js" defer></script>
</head>
<body>
<a class="pular" href="#lista">{t["pular"]}</a>
<svg width="0" height="0" style="position:absolute" aria-hidden="true">{"".join(f'<filter id="t{i}" x="-5%" y="-5%" width="110%" height="110%"><feTurbulence type="fractalNoise" baseFrequency=".02" seed="{i * 7 + 3}"/><feDisplacementMap in="SourceGraphic" scale="6"/></filter>' for i in range(3))}</svg>
<header class="topo">
  <a class="guardar" href="#estante">{t["guardar"]}</a>
  <nav aria-label="Links"><a href="{GH}">GitHub</a><a href="{LINKEDIN}">LinkedIn</a><a class="ir-contato" href="#contato">{t["contato_nome"]}</a>{outra}</nav>
</header>
<main>
<div class="casa">
<section class="estante" id="estante">
  <h1 tabindex="-1"><span class="so-leitor">Daniel Santos</span>{letreiro("DANIEL")}{letreiro("SANTOS")}</h1>
  <div class="intro"><p>{t["intro1"]}</p><p>{t["intro2"]}</p></div>
  <div class="prateleira">
    {rosto("rosto", "aparador")}
    <ul class="lombadas">{"".join(map(lombada, CDS))}</ul>
  </div>
  <p class="legenda" data-padrao="{t["puxe"]}">{t["puxe"]}</p>
</section>
<section class="lista" id="lista">
  <h2><span class="so-leitor">{t["lista_nome"]}</span>{letreiro(t["lista"])}</h2>
  <ul>{"".join(map(linha, CDS))}</ul>
</section>
<section class="contracapa" aria-label="{t["sobre"]}">
  {fone}
  <dl>{faixas}</dl>
  <div class="barras" aria-hidden="true"><svg viewBox="0 0 {x} 46"><path d="{barras}"/></svg>wired.</div>
</section>
<section class="contato" id="contato">
  <h2><span class="so-leitor">{t["contato_nome"]}</span>{letreiro(t["contato"])}</h2>
  <p>{t["contato_txt"]}</p>
  <a class="email" href="mailto:{EMAIL}">{EMAIL.replace("@", "<wbr>@")}</a>
  <p class="lain" lang="en">no matter where you are, everyone is always connected</p>
</section>
</div>
{"".join(map(disco, CDS))}
<nav class="pilha" aria-label="{t["outros"]}"><ul>{"".join(f'<li><a href="#{c["id"]}" style="--cor:{c["cor"]}" aria-label="{c["nome"]}"><span class="cheio">{c["nome"].split(" ")[0]}</span><span class="curto">{c["cat"][:2]}</span></a></li>' for c in CDS)}</ul></nav>
</main>
</body>
</html>
'''


if __name__ == "__main__":
    (RAIZ / "en").mkdir(exist_ok=True)
    (RAIZ / "index.html").write_text(pagina(0), encoding="utf-8", newline="\n")
    (RAIZ / "en/index.html").write_text(pagina(1), encoding="utf-8", newline="\n")
    (RAIZ / "assets/favicon.svg").write_text(f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1254 1254"><rect width="1254" height="1254" rx="200"/><g fill="none" stroke="#fff" stroke-width="46" stroke-linecap="round" stroke-linejoin="round">{"".join(f"<path d={chr(34)}{d}{chr(34)}/>" for d in ROSTO)}</g></svg>\n', encoding="utf-8", newline="\n")
    texto = re.sub(r"<[^>]+>", " ", pagina(0) + pagina(1))
    assert "—" not in texto and "None" not in texto
