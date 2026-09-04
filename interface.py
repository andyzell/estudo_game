import customtkinter as ctk

ctk.set_appearance_mode("Dark")
ctk.set_default_color_theme("blue")

class Aplicativo(ctk.CTk):
    def __init__(self):
        super().__init__()
        self.title("TicTacToe")
        self.geometry("500x500")
        # Container principal onde as telas serão empilhadas
        self.container=ctk.CTkFrame(self)
        self.container.pack(fill="both", expand=True, padx=10,pady=10)
        self.container.grid_rowconfigure(0, weight=1)
        self.container.grid_columnconfigure(0, weight=1)

        # Dicionários
        self.telas={} #telas
        self.btnTabuleiro={} #botões do tabuleiro

        # Instancia as telas
        self.telaInicio()
        self.telaJogo()
        self.telaResultado()

        #validar Jogador1 como "X"
        self.jAtual = "X"
        # Exibe a tela inicial
        self.irPara("inicio")

    def telaInicio(self):
        frame=ctk.CTkFrame(self.container)
        frame.grid(row=0, column=0, sticky="nsew")
        self.telas["inicio"]=frame

        ctk.CTkLabel(frame, text="Jogo da Velha", font=ctk.CTkFont(size=24, weight="bold")).pack(pady=(30, 10))
        
        expl_text=(
            "O Jogo da Velha é um jogo de estratégia simples em turnos.\n"
                "2 jogadores, representados por X e O, devem jogar,\n"
                "formando uma sequência de três marcações, sejam elas \n"
                "horizontal, vertical ou diagonalmente.\n"
                "Se todas as casas do tabuleiro são preenchidas,\n"
                "mas se ninguem marcar, da um empate técnico (velha).\n\n"
        )
        ctk.CTkLabel(frame, text=expl_text, font=ctk.CTkFont(size=14)).pack(pady=10)
        ctk.CTkLabel(frame, text="X/O", font=ctk.CTkFont(size=80, weight="bold")).pack(pady=10)

        ctk.CTkButton(
            frame, 
            text="JOGAR", 
            font=ctk.CTkFont(size=20, weight="bold"),
            command=lambda: self.novoJogo()
        ).pack(pady=10)

    def telaJogo(self):
        frame = ctk.CTkFrame(self.container)
        frame.grid(row=0, column=0, sticky="nsew")
        self.telas["jogo"] = frame
        #status
        self.status = ctk.CTkLabel(
            frame, 
            text="Jogador: ", #default 
            font=ctk.CTkFont(size=20, weight="bold")
        )
        self.status.pack(pady=(15, 5))
        
         #tabuleiro
        frame_tabuleiro = ctk.CTkFrame(frame)
        frame_tabuleiro.pack(padx=20, pady=10, fill="both", expand=True)
        
        for i in range(3):
            frame_tabuleiro.grid_columnconfigure(i, weight=1, uniform="coluna")
            frame_tabuleiro.grid_rowconfigure(i, weight=1, uniform="linha")
        
            posicao = 1
            for lin in range(3):
                for col in range(3):
                    btn = ctk.CTkButton(
                        frame_tabuleiro,
                        text="",  # Começa vazio no jogo
                        font=ctk.CTkFont(size=32, weight="bold"),
                        command=lambda p=posicao: self.logicaTurno(p)
                    )
                    btn.grid(row=lin, column=col, padx=5, pady=5, sticky="nsew")

                    self.btnTabuleiro[posicao] = btn
                    posicao += 1

        ctk.CTkButton(
            frame, 
            text="Voltar", 
            command=lambda: self.irPara("inicio")
        ).pack(pady=(5, 15))

        #será removido assim que o jogo funcionar
        ctk.CTkButton(
                    frame, 
                    text="#teste# Vencer!",
                    font=ctk.CTkFont(size=18, weight="bold"),
                    command=lambda: self.irPara("resultado")
                ).pack(pady=10)

    def telaResultado(self):
            frame = ctk.CTkFrame(self.container)
            frame.grid(row=0, column=0, sticky="nsew")
            self.telas["resultado"] = frame

            ctk.CTkLabel(
                frame, 
                text="Vitoria!", 
                font=ctk.CTkFont(size=24)
            ).pack(pady=20)

            ctk.CTkButton(
                frame, 
                text="Voltar", 
                font=ctk.CTkFont(size=18, weight="bold"),
                command=lambda: self.irPara("inicio")
            ).pack(pady=10)

            ctk.CTkButton(
                frame, 
                text="Jogar Novamente", 
                font=ctk.CTkFont(size=18, weight="bold"),
                command=lambda: self.novoJogo()
            ).pack(pady=10)

    def irPara(self, nome_tela):
        frame = self.telas[nome_tela]
        frame.tkraise()

    def logicaTurno(self, pos):
        btn_clicado = self.btnTabuleiro[pos]
        if btn_clicado.cget("text") != "": return#não sobrescrever jogada

        btn_clicado.configure(text=self.jAtual)
        print(f'Jogador {self.jAtual} marcou a Casa {pos}')
        
        #troca de turno, apos jogar
        if self.jAtual == "X":
            self.jAtual = "O"
        else:
            self.jAtual = "X"
        if self.vitoria():            
            self.irPara("resultado")
            return

    def vitoria(self):
        p = {i: self.btnTabuleiro[i].cget("text") for i in range(1, 10)}
        combinacoes = [
            # Horizontais
            (1, 2, 3), (4, 5, 6), (7, 8, 9),
            # Verticais
            (1, 4, 7), (2, 5, 8), (3, 6, 9),
            # Diagonais
            (1, 5, 9), (3, 5, 7)
        ]
        for a, b, c in combinacoes:
            if p[a] != "" and p[a] == p[b] == p[c]:
                return True
        return False


    def novoJogo(self):
        for btn in self.btnTabuleiro.values():
            btn.configure(text="", state="normal") # Limpa o tabuleiro
        self.irPara("jogo")

janela = Aplicativo()
janela.mainloop()