import customtkinter as ctk

ctk.set_appearance_mode("Dark")     #Dark, System, Light
ctk.set_default_color_theme("blue") #blue, green, dark-blue

class aplicativo(ctk.CTk):
    def __init__(self):
        super().__init__()
        self.title("TicTacToe")
        self.geometry("500x500")

        #criar telas
        self.grid_columnconfigure(0, weight=1)  #personalização de coluna
        self.grid_rowconfigure(2, weight=1)     #personalização de linha

        #criar tela inicial
        self.janela_tinicial=ctk.CTkFrame(
            self, 
            height=400, 
            width=400
            )
        self.janela_tinicial.grid(
            column=0, 
            row=1, 
            sticky="nsew", 
            padx=10, 
            pady=10
            )
        #criar tela de jogo
        #self.janela_tjogo=ctk.CTkFrame(
        #    self, 
        #    height=400, 
        #    width=400
        #    )
        #self.janela_tjogo.grid(
        #    column=0, 
        #    row=1, 
        #    sticky="nsew", 
        #    padx=10, 
        #    pady=10
        #    )
        self.construir_tinicial()
                
    def construir_tinicial(self):
        self.titulo=ctk.CTkLabel(
            self.janela_tinicial, 
            text=("Jogo da Velha"), 
            font=ctk.CTkFont(size=24, weight="bold")
            )
        self.titulo.pack(padx=(10,10), pady=(10,10))

        self.expl=ctk.CTkLabel(
            self.janela_tinicial, 
            text=(
                "O Jogo da Velha é um jogo de estratégia simples em turnos.\n"
                "A dinâmica baseia-se na alternância entre 2 jogadores\n"
                "representados pelos símbolos X e O\n"
                "deve-se formar uma sequência de três marcações \n"
                "horizontal, vertical ou diagonalmente.\n"
                "Se todas as casas do tabuleiro são preenchidas,\n"
                "mas ninguem marque, da um empate técnico (velha).\n\n"
                ), 
            font=ctk.CTkFont(size=14, weight="normal")
            )
        self.expl.pack(padx=(10,10), pady=(40,10))

        self.texto=ctk.CTkLabel(
            self.janela_tinicial, 
            text=("X/O"), 
            font=ctk.CTkFont(size=100, weight="bold")
            )
        self.texto.pack(pady=(20,30))

        self.botao=ctk.CTkButton(
            self.janela_tinicial, 
            text=("JOGAR"), 
            font=ctk.CTkFont(size=24, weight="bold"),
        #    command=self.construir_tjogo()
            )
        self.botao.pack(padx=(10,10), pady=(10,10))

    def construir_tjogo(self):
        #self.botao=ctk.CTkButton(
        #    self.janela_tjogo, 
        #    text=("Voltar a tela inicial"), 
        #    font=ctk.CTkFont(size=24, weight="bold"),
        #    command=self.construir_tinicial()
        #    )
        #self.botao.pack(padx=(10,10), pady=(10,10))
        pass    
            
        
        
        #criar tela de vitória
        #self.construir_tvitoria()

        #preencher telas
        #preencher tela inicial
        #preencher tela de jogo
        #preencher tela de vitoria
        

    
        
    
    def construir_tvitoria():
        pass

janela = aplicativo()
janela.mainloop()