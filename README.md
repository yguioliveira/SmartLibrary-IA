# 📚 SmartLibrary IA

Sistema de gerenciamento de biblioteca desenvolvido em Python com MySQL, com cadastro de livros e usuários, controle de empréstimos e devoluções, e recomendações simples com base no histórico de uso.

O projeto funciona via terminal e simula o funcionamento de uma biblioteca real, desde o cadastro do acervo até o acompanhamento dos empréstimos em andamento.

---

## 🎯 Objetivo

Desenvolver uma solução capaz de gerenciar o acervo e os usuários de uma biblioteca, controlando o ciclo de empréstimo e devolução dos livros e sugerindo novas leituras com base no histórico de cada usuário.

---

## 🚀 Funcionalidades

### 📖 Gerenciamento de livros

- Cadastro, listagem e busca de livros;
- Consulta de livros disponíveis.

### 👤 Gerenciamento de usuários

- Cadastro, listagem e busca de usuários.

### 🔄 Empréstimos e devoluções

- Registro de empréstimos;
- Listagem de empréstimos ativos;
- Devolução de livros.

### 💡 Recomendações

- Sugestões de leitura por usuário, com base no histórico de empréstimos.

---

## 🛠️ Tecnologias utilizadas

- Python 3
- MySQL
- `mysql-connector-python`

---

## 🧠 Conceitos aplicados

Durante o desenvolvimento deste projeto foram aplicados conceitos como:

- Modelagem e integração com banco de dados relacional (MySQL);
- Organização do código em módulos por responsabilidade (livros, usuários, empréstimos, recomendações);
- Uso de variáveis de ambiente para proteger credenciais (`.env`);
- Construção de menus interativos via terminal;
- Lógica de recomendação baseada em histórico de uso.

---

## ▶️ Como executar

1. Clone este repositório:

```
git clone https://github.com/yguioliveira/SmartLibrary-IA.git
cd SmartLibrary-IA
```

2. Instale as dependências:

```
pip install -r requirements.txt
```

3. Crie um arquivo `.env` na raiz do projeto usando o `.env.example` como base:

```
DB_HOST=localhost
DB_USER=root
DB_PASSWORD=sua_senha_aqui
DB_NAME=smartlibrary
```

> O arquivo `.env` não deve ser enviado para o GitHub.

4. Crie o banco de dados:

```sql
CREATE DATABASE smartlibrary;
USE smartlibrary;

CREATE TABLE livros (
    id INT AUTO_INCREMENT PRIMARY KEY,
    titulo VARCHAR(150) NOT NULL,
    autor VARCHAR(100) NOT NULL,
    genero VARCHAR(50) NOT NULL,
    ano INT NOT NULL,
    quantidade INT NOT NULL
);

CREATE TABLE usuarios (
    id INT AUTO_INCREMENT PRIMARY KEY,
    nome VARCHAR(100) NOT NULL,
    email VARCHAR(100) NOT NULL,
    data_cadastro DATETIME DEFAULT CURRENT_TIMESTAMP
);

CREATE TABLE emprestimos (
    id INT AUTO_INCREMENT PRIMARY KEY,
    id_usuario INT NOT NULL,
    id_livro INT NOT NULL,
    data_emprestimo DATETIME DEFAULT CURRENT_TIMESTAMP,
    data_devolucao DATETIME NULL,
    status VARCHAR(20) DEFAULT 'emprestado',
    FOREIGN KEY (id_usuario) REFERENCES usuarios(id),
    FOREIGN KEY (id_livro) REFERENCES livros(id)
);
```

5. Execute o programa:

```
python main.py
```

---

## 🎓 Contexto acadêmico

Projeto desenvolvido como atividade pessoal para consolidar conhecimentos de Python e integração com banco de dados.

---

## 📌 Status

MVP finalizado, com as funcionalidades principais de biblioteca e recomendações simples em funcionamento.
