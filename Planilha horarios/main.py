import sqlite3 as lite 
import tkinter as tk 
from tkinter import ttk
from tkinter import messagebox
from datetime import datetime


#Inicio da interface ------------------------------------------------------------------------------------------------------------------------

root = tk.Tk()
root.title("Escalação das Salas")
root.configure(bg="#D8E3E7")
root.geometry("800x800")
root.resizable(True, True) #Deixa responsivo 

# Fim do inicio da interface ----------------------------------------------------------------------------------------------------------------

# Frames Principais ----------------------------------------------------------------------------------------------------------------

#Primeiro Frame
frame1 = tk.Frame(root)
frame1.pack(fill="x")

#Parte da planinha
frame2 = tk.Frame(root, bg="#89A6A8", bd=4, highlightbackground="#496A74", highlightthickness=6)
frame2.place(relx=0.02, rely=0.48, relwidth=0.96, relheight=0.46)

# Fim dos frames principais  -------------------------------------------------------------------------------------------------------

# Seção das informações  --------------------------------------------------------------------

#Frame do topo 
topo = tk.Frame(frame1, bg="#496A74", padx=40, pady=40)
topo.pack(fill="x")

# Label do Titulo 
titulo = tk.Label(topo, bg="#496A74", padx=20, pady=20, text="Planilha Salas", font=("Verdana", 20, "bold"), fg="#D8E3E7")
titulo.grid(row=0, column=1, sticky="w", padx=10)


#Label do titulo das informações
titulo_info = tk.Label(topo, text="Adicione as informações ", bg="#496A74", padx=10, pady=10, font=("Verdana", 18, "bold"), fg="#D8E3E7")
titulo_info.grid(row=1, column=1, sticky="w", padx=10 )

#Frame das informações 
info = tk.Frame(topo, padx=40, pady=40, bg="#89A6A8")
info.grid(row=2, column=1, sticky="w", padx=10)

#Função para o label dos entrys das informações 
def entrys_informacoes(texto, row):
    tk.Label(info, text=texto, font=("Verdana", 16, "bold"), bg="#496A74", fg="#D8E3E7").grid(row=row, column=2, sticky="w", pady=5)
    entry = tk.Entry(info, font=("Verdana", 14), width=15)
    entry.grid(row=row, column=3, padx=5)
    return entry 

#Entry da data
entry_data = entrys_informacoes("Data", 0)

#Entry da sala
entry_sala = entrys_informacoes("Sala desejada: ", 1)

#Entry do professor(a)
entry_professor = entrys_informacoes("Professor responsável: ", 2)

# Fim da seção das informações  ---------------------------------------------------------------------------------------------------

# Seção dos cursos ---------------------------------------------------------------------------------------------------------------
 
curso = tk.Frame(topo, padx=45, pady=80, bg="#89A6A8")
curso.grid(row=2, column=2, sticky="w", padx=20)

#Parte do tiulo dos cursos 
titulo_curso = tk.Label(topo, bg="#496A74", padx=20, pady=20, text="Escolha um curso", font=("Verdana", 18, "bold"), fg="#D8E3E7")
titulo_curso.grid(row=1, column=2, sticky="w", padx=10)


escolhas = ["Automação", "A.D.S"] #Array das escolhas dos cursos

curso_selecionado = tk.StringVar() #Variavel que armazena o curso escolhido


#Função para selecionar o curso escolhido 
def selecionar_curso(opcao):
    print(f"Curso selecionado: {opcao}")
    curso_selecionado.set(opcao)

#Função para a escolha dos curso 
for i, escolha in enumerate(escolhas):
    botao_curso = tk.Button(
        curso,
        text=escolha,
        font=("Verdana", 16, "bold"), bg="#496A74", highlightthickness=0, fg="#D8E3E7", bd=0, 
        command= lambda opcao=escolha: selecionar_curso(opcao)
    )
    botao_curso.grid(row=1, column=i, padx=5, pady=5)

# Fim da seção de cursos ---------------------------------------------------------------------------------------------------------


#Criação da tabela -----------------------------------------------------------------------------------------------------------

#Estilização da tabela 
style = ttk.Style()

#Função para trocar a cor entre as linhas
def trocar_de_cor(idx):
    if idx % 2 == 0:
        return "RowOdd"  
    else:
        return"RowEven"


style.configure("Treeview.Heading", #Estilização do cabeçalho da tabela 
                font=("Verdana", 14),
                background="#89A6A8",
                foreground="#496A74",
                padding=10)

style.configure("RowOdd.Treeview",
                )

style.configure("RowEven.Treeview",
                background="#89A6A8",  # Cor de fundo
                foreground="#496A74",
                rowheight=50,           # Altura das linhas
                fieldbackground="#D3D3D3")


#Fazer a tabela 
tabela_salas = ttk.Treeview(frame2, height=3, columns=("col1", "col2", "col3", "col4"))
tabela_salas.heading("#1", text="Data")
tabela_salas.heading("#2", text="Curso")
tabela_salas.heading("#3", text="Sala")
tabela_salas.heading("#4", text="Professor")

tabela_salas.column("#0", width=1)
tabela_salas.column("#1", width=50)
tabela_salas.column("#2", width=100)
tabela_salas.column("#3", width=150)
tabela_salas.column("#4", width=200)

#Configurar as tags para alternar as cores 
tabela_salas.tag_configure('RowOdd', background="#496A74", foreground="#D3D3D3", font=("Verdana", 14, "bold"))

tabela_salas.tag_configure('RowEven', background="#D3D3D3", foreground="#496A74", font=("Verdana", 14, "bold"))

tabela_salas.place(relx=0.02, rely=0.02, relwidth=0.96, relheight=0.9)

scrool_tabela = tk.Scrollbar(frame2, orient='vertical', command=tabela_salas.yview)
tabela_salas.configure(yscrollcommand=scrool_tabela.set)
scrool_tabela.place(relx=0.96, rely=0.02, relheight=0.9)

#Fim da criação da tabela ---------------------------------------------------------------------------------------------------

#Função para adicionar as informações ---------------------------------------------------------------------------------------
def adicionar_informacoes():
    sala = entry_sala.get()
    curso = curso_selecionado.get()
    professor = entry_professor.get()
    data = entry_data.get()

    #Validação do formato da data
    try:
        data_formatada = datetime.strptime(data, "%d/%m/%Y").strftime("%Y-%m-%d")
    except ValueError:
        messagebox.showwarning("Data inválida", "Por favor, insira a data no formato DD/MM/YYYY.")
        return
    
    if sala and data_formatada and curso and professor:  
        try:
            conec = lite.connect('SQL\planinha_salas.db') #Conexão com o banco de dados
            cur = conec.cursor()
            cur.execute("""
                INSERT OR IGNORE INTO tabela(data, sala, professor, curso)
                VALUES (?, ?, ?, ?)
            """, (data_formatada, sala, professor, curso))
            conec.commit()
            print("Dados cadastrados no banco de dados!")

            messagebox.showinfo("Sucesso!", "Informações registradas com sucesso!, Boa Aula!")

            num_linhas = len(tabela_salas.get_children()) #Indice de cada linha da tabela 
            tag = 'RowEven' if num_linhas % 2 == 0 else 'RowOdd'
            
            #Adicionar dados na tabela 
            tabela_salas.insert("", "end", values=(data_formatada, curso, sala, professor), tags=(tag,)) 

        except lite.Error as e:
            print("Erro ao cadastrar informações no banco de dados!")
            messagebox.showerror("Erro!", f"Erro ao cadastrar informações: {e}")
    else:
        messagebox.showwarning("Campos Obrigatórios", "Porfavor, preencha todos os campos!")

#Botão para adicionar informações 
btn_adicionar = tk.Button(topo, text="Adicionar Informações", font=("Verdana", 16, "bold"), bg="#D8E3E7", highlightthickness=0, fg="#496A74", bd=0, command=adicionar_informacoes)
btn_adicionar.grid(row=2, column=3, pady=20, padx=10, sticky="ew")



#Loop 
root.mainloop()