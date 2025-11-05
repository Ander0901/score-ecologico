import flet as ft
from openpyxl import load_workbook

ARQUIVO = "usuarios.xlsx"
wb = load_workbook(ARQUIVO)
ws = wb.active

pontosagua = 00
pontoslixo = 00
pontosenergia = 00
pontossocial = 00

perfil = ''
senha = ''

def main(page: ft.Page):
    page.theme_mode = ft.ThemeMode.LIGHT
    page.window.width = 700
    page.window.height = 700
    page.horizontal_alignment = ft.CrossAxisAlignment.CENTER
    page.padding=20

    def r():
        page.update()

    def questionario(e=None):
        page.controls.clear()
        r()
        page.add(
            ft.Text(
            "Tópicos",
            size=50, 
            weight=ft.FontWeight.BOLD, 
            color="#1E4F2F"
        ),
            ft.ElevatedButton(
                "Água",
                width=600,
                color="#1E4F2F",
                on_click=agua,
                style=ft.ButtonStyle(
                text_style=ft.TextStyle(size=20)
            )),
            ft.ElevatedButton(
                "Lixo",
                width=600,
                color="#1E4F2F",
                on_click=lixo,
                style=ft.ButtonStyle(
                text_style=ft.TextStyle(size=20)
            )),
            ft.ElevatedButton(
                "Energia",
                width=600,
                color="#1E4F2F",
                on_click=energia,
                style=ft.ButtonStyle(
                text_style=ft.TextStyle(size=20)
            )),
            ft.ElevatedButton(
                "Comunidade",
                width=600,
                color="#1E4F2F",
                on_click=social,
                style=ft.ButtonStyle(
                text_style=ft.TextStyle(size=20)
            ))
            )

    def agua(e):
        page.controls.clear()
        r()

        page.title = "Questionário Agua"
        page.scroll = ft.ScrollMode.AUTO
        page.bgcolor = "#F7FFF7"  # Fundo claro 

        perguntas = [
            {
                "texto": (" 1) Semanalmente, você lava seu carro de forma ecológica com lavagem a seco?"),
                "opcoes": ["Sim", "Não"],
                "correta": "Sim"
            },
            {
                "texto": (" 2 ) Essa semana houve reutilização da água da chuva ou da máquina de lavar?"),
                "opcoes": ["Sim", "Não"],
                "correta": "Sim"
            },
            {
                "texto": (" 3) Quantos banhos você tomou essa semana?"),
                "opcoes": ["0-14", "14-17", "18-21"],
                "correta": "0-14"
            },
            {
                "texto": (" 4) Essa semana enquanto você lavava a louça, desligava a torneira?"),
                "opcoes": ["Sim", "Não"],
                "correta": "Sim"
            },
            {
                "texto": (" 5) Essa semana, você reaproveitou a água utilizada na lavagem de roupas para limpar áreas externas ou banheiros em sua residência?"),
                "opcoes": ["Sim", "Não"],
                "correta": "Sim"
            },
        ]

        selecoes = []  # Guardará os RadioGroups
        containers = [] # Guarda os containers para colorir na validação

        lista = ft.Column(spacing=15)

        for pergunta in perguntas:
            # Cria RadioGroup com as opções
            radios = ft.RadioGroup(
                content=ft.Row(
                    [ft.Radio(value=op, label=op, label_style=ft.TextStyle(color="black")) for op in pergunta["opcoes"]],
                    spacing=20
                )
            )

            selecoes.append(radios)

            # Cria o card visual da pergunta
            card = ft.Container(
                content=ft.Column([
                    ft.Text(pergunta["texto"], size=16, weight="bold", color="#000000"),
                    radios
                ]),
                padding=15,
                border_radius=12,
                bgcolor="#CCF1D5",
                shadow=ft.BoxShadow(blur_radius=4, color="#8BC999", spread_radius=0.5),
            )

            containers.append(card)
            lista.controls.append(card)

        # Finaliza e valida
        def finalizar(e):
            erros = False

            # Validação: se não respondeu, borda vermelha
            for card, selecao in zip(containers, selecoes):
                if selecao.value is None:
                    card.border = ft.border.all(2, "red")
                    erros = True
                else:
                    card.border = None

            if erros:
                page.update()
                return

            # Calcula pontuação
            pontos = 0
            for resp, pergunta in zip(selecoes, perguntas):
                if resp.value == pergunta["correta"]:
                    pontos += 5
            global pontosagua
            pontosagua = pontos

            # Pop-up do resultado
            dialog = ft.AlertDialog(
                modal=True,
                title=ft.Text("Resultado"),
                content=ft.Text(f"Você fez {pontos} de {len(perguntas)*5} pontos!"),
                actions=[ft.TextButton("OK", on_click=lambda e: page.close(dialog))]
            )
            questionario()

            page.open(dialog)

        page.add(
            ft.Text("Questionário Ecológico", size=28, weight="bold", color="#1B4D20"),
            lista,
            ft.ElevatedButton("Finalizar", bgcolor="#3FA34D", color="white", on_click=finalizar)
        )

        page.add(ft.ElevatedButton("voltar", on_click=questionario))

    def lixo(e):
        page.controls.clear()
        r()

        page.title = "Questionário Ecológico"
        page.scroll = ft.ScrollMode.AUTO #ativa o scroll da pagina
        page.bgcolor = "#F7FFF7"  # fundo claro 

        perguntas = [
            (" 1) Essa semana, você separa o lixo corretamente?", ""),
            (" 2) Essa semana, você reutilizou os restos de alimentos para compostagem?", ""),
            (" 3) Nas suas ultimas compras desta semana, você utilizou sacolas reutilizaveis em vez de sacolas plasticas?", ""),
            (" 4) Essa semana, você descartou corretamente as Pilhas, eletronicos e baterias em locais apropriados para este tipo de residuo?", ""),
            (" 5) Essa semana, você se preocupou com o consumo excessivo de produtos com embalagens ou dificil reciclagem?", ""),
        ]

        selecoes = [] #criacao da lista vazia para os radiogroups
        containers = []  # usado para alterar cor caso esteja sem resposta

        lista = ft.Column(spacing=15)

        for texto, icone in perguntas:

            #respostas das perguntas
            respostas = ft.RadioGroup(
                content=ft.Row([
                    ft.Radio(value="Sim", label="Sim", label_style=ft.TextStyle(color="black")),
                    ft.Radio(value="Não", label="Não", label_style=ft.TextStyle(color="black")),
                ])
            )

            selecoes.append(respostas)

            #texto dentro das caixas(perguntas)
            card = ft.Container(
                content=ft.Column([
                    ft.Text(f"{icone}  {texto}", size=16, weight="bold", color="#000000"),
                    respostas
                ]),

                #cor da sombra atras das caixas de texto
                padding=15,
                border_radius=12,
                bgcolor="#CCF1D5",
                shadow=ft.BoxShadow(blur_radius=4, color="#8BC999", spread_radius=0.5),
            )

            containers.append(card)
            lista.controls.append(card)

        def finalizar(e):
            erros = False

            # Validação: marcar em vermelho perguntas que não foram respondidas
            for card, selecao in zip(containers, selecoes):
                if selecao.value is None:
                    card.border = ft.border.all(2, "red")
                    erros = True
                else:
                    card.border = None

            if erros:
                page.update()
                return

            # Se chegou aqui, tudo foi respondido → calcular pontuação
            pontos = sum(5 for s in selecoes if s.value == "Sim")
            global pontoslixo
            pontoslixo = pontos


            #mensagem do pop up
            dialog = ft.AlertDialog(
                modal=True,
                title=ft.Text("Resultado"),
                content=ft.Text(f"Você fez {pontos} de {len(perguntas)*5} pontos!"),
                actions=[
                    ft.TextButton("OK", on_click=lambda e: page.close(dialog))
                ]
            )

            #abre o pop up que mostra o resultado
            page.open(dialog)  
            questionario()

        page.add(
            ft.Text("Questionário Ecológico", size=28, weight="bold", color="#1B4D20"),
            lista,
            ft.ElevatedButton("Finalizar", bgcolor="#3FA34D", color="white", on_click=finalizar)
        )

        page.add(ft.ElevatedButton("voltar", on_click=questionario))

    def energia(e):
        page.controls.clear()
        r()

        page.title = "Questionário Ecológico"
        page.scroll = ft.ScrollMode.AUTO #ativa o scroll da pagina
        page.bgcolor = "#F7FFF7"  # fundo claro 

        perguntas = [
            (" 1) Essa semana você apagava as luzes ao sair dos cômodos?", ""),
            (" 2) Essa semana você desligava da tomada aparelhos fora de uso?", ""),
            (" 3) Essa semana você aproveitou a luz solar antes de acender lâmpadas?", ""),
            (" 4) Essa semana você usou ventilador/ar condicionado de forma consciente?", ""),
            (" 5) Essa semana você Pensou em trocar aparelhos antigos por mais econômicos?", ""),
        ]

        selecoes = [] #criacao da lista vazia para os radiogroups
        containers = []  # usado para alterar cor caso esteja sem resposta

        lista = ft.Column(spacing=15)

        for texto, icone in perguntas:

            #respostas das perguntas
            respostas = ft.RadioGroup(
                content=ft.Row([
                    ft.Radio(value="Sim", label="Sim", label_style=ft.TextStyle(color="black")),
                    ft.Radio(value="Não", label="Não", label_style=ft.TextStyle(color="black")),
                ])
            )

            selecoes.append(respostas)

            #texto dentro das caixas(perguntas)
            card = ft.Container(
                content=ft.Column([
                    ft.Text(f"{icone}  {texto}", size=16, weight="bold", color="#000000"),
                    respostas
                ]),

                #cor da sombra atras das caixas de texto
                padding=15,
                border_radius=12,
                bgcolor="#CCF1D5",
                shadow=ft.BoxShadow(blur_radius=4, color="#8BC999", spread_radius=0.5),
            )

            containers.append(card)
            lista.controls.append(card)

        def finalizar(e):
            erros = False

            # Validação: marcar em vermelho perguntas que não foram respondidas
            for card, selecao in zip(containers, selecoes):
                if selecao.value is None:
                    card.border = ft.border.all(2, "red")
                    erros = True
                else:
                    card.border = None

            if erros:
                page.update()
                return

            # Se chegou aqui, tudo foi respondido → calcular pontuação
            pontos = sum(5 for s in selecoes if s.value == "Sim")
            global pontosenergia
            pontosenergia = pontos


            #mensagem do pop up
            dialog = ft.AlertDialog(
                modal=True,
                title=ft.Text("Resultado"),
                content=ft.Text(f"Você fez {pontos} de {len(perguntas)*5} pontos!"),
                actions=[
                    ft.TextButton("OK", on_click=lambda e: page.close(dialog))
                ]
            )

            #abre o pop up que mostra o resultado
            page.open(dialog)  
            questionario()

        page.add(
            ft.Text("Questionário Ecológico", size=28, weight="bold", color="#1B4D20"),
            lista,
            ft.ElevatedButton("Finalizar", bgcolor="#3FA34D", color="white", on_click=finalizar)
        )

        page.add(ft.ElevatedButton("voltar", on_click=questionario))

    def social(e):
        page.controls.clear()
        r()

        page.title = "Questionário Ecológico"
        page.scroll = ft.ScrollMode.AUTO #ativa o scroll da pagina
        page.bgcolor = "#F7FFF7"  # fundo claro 

        perguntas = [
            (" 1) Essa semana você participa ou já participou de mutirões comunitários de limpeza de ruas, praças ou áreas verdes?", ""),
            (" 2) Essa semana, você ajudou a manter limpos os espaços públicos do seu bairro, evitando jogar lixo no chão ou recolhendo algum resíduo encontrado?", ""),
            (" 3) Essa semana, você colaborou com alguma iniciativa comunitária de plantio, cuidado com jardins, hortas ou áreas verdes do bairro?", ""),
            (" 4) Essa semana, você incentivou familiares, amigos ou vizinhos a adotarem hábitos sustentáveis na comunidade (como reciclagem ou economia de água/energia)?", ""),
            (" 5) Essa semana, você contribuiu para manter a área externa da sua residência limpa e livre de resíduos que possam ser levados pela chuva ou vento para o meio ambiente?", ""),
        ]

        selecoes = [] #criacao da lista vazia para os radiogroups
        containers = []  # usado para alterar cor caso esteja sem resposta

        lista = ft.Column(spacing=15)

        for texto, icone in perguntas:

            #respostas das perguntas
            respostas = ft.RadioGroup(
                content=ft.Row([
                    ft.Radio(value="Sim", label="Sim", label_style=ft.TextStyle(color="black")),
                    ft.Radio(value="Não", label="Não", label_style=ft.TextStyle(color="black")),
                ])
            )

            selecoes.append(respostas)

            #texto dentro das caixas(perguntas)
            card = ft.Container(
                content=ft.Column([
                    ft.Text(f"{icone}  {texto}", size=16, weight="bold", color="#000000"),
                    respostas
                ]),

                #cor da sombra atras das caixas de texto
                padding=15,
                border_radius=12,
                bgcolor="#CCF1D5",
                shadow=ft.BoxShadow(blur_radius=4, color="#8BC999", spread_radius=0.5),
            )

            containers.append(card)
            lista.controls.append(card)

        def finalizar(e):
            erros = False

            # Validação: marcar em vermelho perguntas que não foram respondidas
            for card, selecao in zip(containers, selecoes):
                if selecao.value is None:
                    card.border = ft.border.all(2, "red")
                    erros = True
                else:
                    card.border = None

            if erros:
                page.update()
                return

            # Se chegou aqui, tudo foi respondido → calcular pontuação
            pontos = sum(5 for s in selecoes if s.value == "Sim")
            global pontossocial
            pontossocial=pontos

            #mensagem do pop up
            dialog = ft.AlertDialog(
                modal=True,
                title=ft.Text("Resultado"),
                content=ft.Text(f"Você fez {pontos} de {len(perguntas)*5} pontos!"),
                actions=[
                    ft.TextButton("OK", on_click=lambda e: page.close(dialog))
                ]
            )

            #abre o pop up que mostra o resultado
            page.open(dialog)  
            questionario()

        page.add(
            ft.Text("Questionário Ecológico", size=28, weight="bold", color="#1B4D20"),
            lista,
            ft.ElevatedButton("Finalizar", bgcolor="#3FA34D", color="white", on_click=finalizar)
        )

        page.add(ft.ElevatedButton("voltar", on_click=questionario))

    def score(e=None):
        global score_final
        score_final=pontossocial+pontosagua+pontosenergia+pontoslixo
                
        aguap = pontosagua/25*100
        dicaagua = ''
        lixop = pontoslixo/25*100
        dicalixo = ''
        energiap = pontosenergia/25*100
        dicaenergia = ''
        socialp = pontossocial/25*100
        dicasocial = ''
        
        if aguap >= 50:
            dicaagua="Seu consumo de água essa semana está ótimo, prossiga assim para evitar o desperdício"
        elif aguap == 0:
            dicaagua=''
        else:
            dicaagua='Infelizmente seu consumo de água está muito alto, busque diminuir o gasto semanal para evitar maior desperdício'
        
        if lixop >= 50:
            dicalixo=" Você tem descartado o lixo de forma consciente e ecológica, prossiga assim"
        elif lixop == 0:
            dicalixo=''
        else:
            dicalixo='Você tem descartado o lixo de forma pouco ecológica, busque ter um descarte mais consciente para evitar a poluição do meio ambiente'
       
        if energiap >= 50:
            dicaenergia=" Seu gasto de energia é satisfatório, prossiga assim"
        elif energiap == 0:
            dicaenergia=''
        else:
            dicaenergia='Seu gasto de energia está muito alto, busque ter um gasto mais consciente'

        if socialp >= 50:
            dicasocial="Suas ações na sua comunidade são muito satisfatórias, permaneça assim"
        elif socialp == 0:
            dicasocial=''
        else:
            dicasocial='Seu desempenho ecológica dentro da sua comunidade tem sido desanimador, procure ser mais ativo sustentavelmente na sua comunidade'

        page.add(
            ft.Column(
                [
                    ft.Container(
                                content=ft.Column(
                                    [
                                        ft.Icon(ft.Icons.COTTAGE_ROUNDED, size=35, color='#486623'),
                                        ft.Text(str(score_final), size=60, color='#486623'),
                                    ],
                                    alignment=ft.MainAxisAlignment.CENTER,
                                    horizontal_alignment=ft.CrossAxisAlignment.CENTER,
                                    spacing=5,
                                ),
                                padding=10,
                                border=ft.border.all(2, ft.Colors.GREEN_800),
                                width=200,
                                height=150,
                                border_radius=25,
                                alignment=ft.alignment.center,
                            ),

                    ft.Row(
                        [
                           ft.Container(
                                content=ft.Column(
                                    [
                                        ft.Icon(ft.Icons.WATER_DROP, size=35, color='#486623'),
                                        ft.Text(str(aguap), size=30, color='#486623'),
                                    ],
                                    alignment=ft.MainAxisAlignment.CENTER,
                                    horizontal_alignment=ft.CrossAxisAlignment.CENTER,
                                    spacing=5,
                                ),
                                padding=10,
                                border=ft.border.all(2, ft.Colors.GREEN_800),
                                width=100,
                                height=100,
                                border_radius=25,
                                alignment=ft.alignment.center,
                            ),
                            ft.Container(
                                content=ft.Column(
                                    [
                                        ft.Icon(ft.Icons.RESTORE_FROM_TRASH, size=35, color='#486623'),
                                        ft.Text(str(lixop), size=30, color='#486623'),
                                    ],
                                    alignment=ft.MainAxisAlignment.CENTER,
                                    horizontal_alignment=ft.CrossAxisAlignment.CENTER,
                                    spacing=5,
                                ),
                                padding=10,
                                border=ft.border.all(2, ft.Colors.GREEN_800),
                                width=100,
                                height=100,
                                border_radius=25,
                                alignment=ft.alignment.center,
                            ),
                            ft.Container(
                                content=ft.Column(
                                    [
                                        ft.Icon(ft.Icons.ENERGY_SAVINGS_LEAF, size=35, color='#486623'),
                                        ft.Text(str(energiap), size=30, color='#486623'),
                                    ],
                                    alignment=ft.MainAxisAlignment.CENTER,
                                    horizontal_alignment=ft.CrossAxisAlignment.CENTER,
                                    spacing=5,
                                ),
                                padding=10,
                                border=ft.border.all(2, ft.Colors.GREEN_800),
                                width=100,
                                height=100,
                                border_radius=25,
                                alignment=ft.alignment.center,
                            ),
                            ft.Container(
                                content=ft.Column(
                                    [
                                        ft.Icon(ft.Icons.PEOPLE_SHARP, size=35, color='#486623'),
                                        ft.Text(str(socialp), size=30, color='#486623'),
                                    ],
                                    alignment=ft.MainAxisAlignment.CENTER,
                                    horizontal_alignment=ft.CrossAxisAlignment.CENTER,
                                    spacing=5,
                                ),
                                padding=10,
                                border=ft.border.all(2, ft.Colors.GREEN_800),
                                width=100,
                                height=100,
                                border_radius=25,
                                alignment=ft.alignment.center,
                            ),
                        ],
                        alignment=ft.MainAxisAlignment.CENTER,
                        spacing=20,
                    ),
                    ft.Row(
                        [
                            ft.Container(ft.Text("Dicas para melhora", size=25, color='#1E4F2F'))
                        ],
                        alignment=ft.MainAxisAlignment.CENTER,
                        spacing=50,
                    ),
                    ft.Row(
                        [
                            ft.Container(ft.Text(dicaagua))
                        ],
                        alignment=ft.MainAxisAlignment.CENTER,
                    ),
                    ft.Row(
                        [
                            ft.Container(ft.Text(dicalixo))
                        ],
                        alignment=ft.MainAxisAlignment.CENTER,
                    ),
                    ft.Row(
                        [
                            ft.Container(ft.Text(dicaenergia))
                        ],
                        alignment=ft.MainAxisAlignment.CENTER,
                    ),
                    ft.Row(
                        [
                            ft.Container(ft.Text(dicasocial))
                        ],
                        alignment=ft.MainAxisAlignment.CENTER,
                    )
                ],
                alignment=ft.MainAxisAlignment.CENTER,
                horizontal_alignment=ft.CrossAxisAlignment.CENTER,
                spacing=20
            )
        )
    
    def mudar_aba(e):
        page.controls.clear()
        r()                
        match e.control.selected_index:
            case 0: #questionario
                questionario()
            case 1: #score
                page.controls.clear()
                r()
                score()
            case 2: #Perfil
                page.controls.clear()
                r()
                perfil()

    def homePage(e=None):
        page.controls.clear() # type: ignore
        r()
        score()

        page.appbar = ft.AppBar(
            leading=ft.Container(
                ft.Image(
                    src="assets/img/EcoScore2.png",
                    width=200,
                    height=200
                ),
                padding=ft.padding.only(top=8, bottom=0)
            ),
            title=ft.Text("ECO SCORE"),
            actions=[
                ft.IconButton(icon=ft.Icons.LOGOUT, on_click=login),
            ],
            center_title=True,
            bgcolor=ft.Colors.SURFACE_CONTAINER_HIGHEST,
        )
        page.navigation_bar = ft.NavigationBar(
            selected_index=1,
            on_change=mudar_aba,
            destinations=[
                ft.NavigationBarDestination(icon=ft.Icon(ft.Icons.BOOK, color="#486623"), label='Questionario'),
                ft.NavigationBarDestination(icon=ft.Icon(ft.Icons.SCORE, color="#486623"), 
                label='Score')
            ],
        )
        
        r()

    def cadastro(e):
        def cadastrar_click(e):
            #para tirar espaço antes e depois no dado recebido
            nome_val = nome.value.strip() # type: ignore
            email_val = email.value.strip() # type: ignore
            senha_val = senha.value.strip() # type: ignore
            senhaC_val = senhaC.value.strip() # type: ignore

            #caso o user nao preencha todos os campos
            if not nome_val or not email_val or not senha_val or not senhaC_val:
                snackbar = ft.SnackBar(
                    ft.Text("Preencha todos os campos"),
                    bgcolor=ft.Colors.RED,
                    show_close_icon=True
                )
                page.overlay.append(snackbar)
                snackbar.open = True
                r()
                return  
            # verificar se senhas batem
            if senha_val != senhaC_val:
                snackbar = ft.SnackBar(ft.Text("Senhas não coincidem"), bgcolor=ft.Colors.RED, show_close_icon=True)
                page.overlay.append(snackbar)
                snackbar.open = True
                r()
                return

            # verificar se email já existe
            for linha in ws.iter_rows(min_row=2, values_only=True):
                if linha[1] == email_val: 
                    snackbar = ft.SnackBar(ft.Text("Email já cadastrado"), bgcolor=ft.Colors.RED, show_close_icon=True)
                    page.overlay.append(snackbar)
                    snackbar.open = True
                    r()
                    return

            # salvar novo usuário
            ws.append([nome_val, email_val, senha_val])
            wb.save(ARQUIVO)

            snackbar = ft.SnackBar(ft.Text("Cadastro realizado com sucesso!"), bgcolor=ft.Colors.GREEN, show_close_icon=True)
            page.overlay.append(snackbar)
            snackbar.open = True
            r()
            login()
        page.controls.clear()
        r()

        logo=ft.Row(
                [
                    ft.Container(
                        ft.Image(src="assets/img/EcoScore2.png", width=200, height=200),
                        padding=ft.padding.only(top=8, bottom=0)
                    )
                ],
                alignment=ft.MainAxisAlignment.CENTER,
                spacing=10
            )
        
        titulo = ft.Text(
            "CADASTRO", 
            size=30, 
            weight=ft.FontWeight.BOLD, 
            color="#1E4F2F"
            )
        nome = ft.TextField(
            label="Usuario", 
            width=300, 
            on_submit=cadastrar_click,
            focused_border_color="#65B307", 
            cursor_color='#65B307', 
            label_style=ft.TextStyle(color="#3A6604"),
            border_color="#486623"
            )
        email = ft.TextField(
            label="Email", 
            width=300, 
            on_submit=cadastrar_click,
            focused_border_color="#65B307", 
            cursor_color='#65B307',
            border_color="#486623", 
            label_style=ft.TextStyle(color="#3A6604")
            )
        senha = ft.TextField(
            label="Senha", 
            password=True, 
            width=300, 
            can_reveal_password=True, 
            on_submit=cadastrar_click,
            focused_border_color="#65B307", 
            cursor_color='#65B307', 
            border_color="#486623",
            label_style=ft.TextStyle(color="#3A6604")
            )
        senhaC = ft.TextField(
            label="Confirmar Senha", 
            password=True, 
            width=300, 
            on_submit=cadastrar_click, 
            can_reveal_password=True,
            focused_border_color="#65B307", 
            cursor_color='#65B307', 
            border_color="#486623",
            label_style=ft.TextStyle(color="#3A6604"))
        
        botao = ft.ElevatedButton(
            "Cadastrar", 
            width=300, 
            on_click=cadastrar_click, 
            color="#ffffff", 
            bgcolor="#65B307")
        loginb = ft.TextButton(
            "Fazer Login", 
            width=300, 
            on_click=login, 
            style=ft.ButtonStyle(color=ft.Colors.GREEN_800 ) )

        page.add(logo,titulo, nome, email, senha, senhaC, botao, loginb)
        r()

    def login(e=None):
        page.appbar = None
        page.navigation_bar = None
        page.controls.clear() # type: ignore
        r()

        global score_final
        global pontosenergia
        global pontoslixo
        global pontossocial
        global pontosagua
        pontosagua = 0
        pontoslixo = 0
        pontosenergia = 0
        pontossocial = 0
        score_final = 0

        def login_click(e):
            
            nome_val = nome.value.strip()
            senha_val = senha.value.strip()

            encontrado = False

            for linha in ws.iter_rows(min_row=2, values_only=True):
                if linha[0] == nome_val and linha[2] == senha_val:
                    encontrado = True
                    break

            if encontrado:
                snackbar = ft.SnackBar(ft.Text("Login feito com sucesso"), bgcolor=ft.Colors.GREEN, show_close_icon=True)
                page.overlay.append(snackbar)
                snackbar.open = True

                r()
                homePage()
            else:
                snackbar = ft.SnackBar(ft.Text("Senha ou usuário errado"), bgcolor=ft.Colors.RED, show_close_icon=True)
                page.overlay.append(snackbar)
                snackbar.open = True
                r()

        logo=ft.Row(
            [ft.Container(
                ft.Image(
                    src="assets/img/EcoScore2.png", 
                    width=200, 
                    height=200),
                    padding=ft.padding.only(top=8, bottom=0
                ))],
            alignment=ft.MainAxisAlignment.CENTER,
            spacing=10
        )
        
        titulo = ft.Text(
            "LOGIN", 
            size=30, 
            weight=ft.FontWeight.BOLD, 
            color="#1E4F2F")
        nome = ft.TextField(
            label="Nome", 
            width=300, 
            on_submit=login_click,
            focused_border_color="#65B307", 
            cursor_color='#65B307',
            border_color="#486623",
            label_style=ft.TextStyle(color="#3A6604"))
        senha = ft.TextField(
            label="Senha", 
            password=True, 
            width=300, 
            can_reveal_password=True, 
            on_submit=login_click, 
            focused_border_color="#65B307",
            cursor_color='#65B307',
            border_color="#486623",
            label_style=ft.TextStyle(color="#3A6604"),
            )

        enter = ft.ElevatedButton(
            "Login", 
            width=300, 
            on_click=login_click, 
            color="#ffffff", 
            bgcolor="#65B307")
        cadastrar = ft.TextButton(
            "Criar conta", 
            width=300, 
            on_click=cadastro, 
            style=ft.ButtonStyle(color=ft.Colors.GREEN_900 ))

        page.add(logo,titulo, nome, senha, enter, cadastrar)
        r()

    login()

ft.app(main)
