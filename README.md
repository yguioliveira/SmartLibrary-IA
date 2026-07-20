# SmartLibrary IA

Sistema de gerenciamento de biblioteca feito em Python com MySQL.

O projeto funciona pelo terminal e permite gerenciar livros, usuários, empréstimos, devoluções e recomendações simples com base no histórico de empréstimos do usuário.

## Funcionalidades

- Cadastro, listagem e busca de livros
- Cadastro, listagem e busca de usuários
- Registro de empréstimos
- Listagem de empréstimos
- Devolução de livros
- Recomendações por usuário
- Listagem de livros disponíveis

## Tecnologias

- Python
- MySQL
- mysql-connector-python

## Estrutura

```text
smartlibrary-ia/
├── database.py
├── livros.py
├── usuarios.py
├── emprestimos.py
├── recomendacoes.py
├── main.py
├── utils.py
├── requirements.txt
└── README.md
```

## Configuração

Instale as dependências:

```bash
pip install -r requirements.txt
```

Crie um arquivo `.env` na raiz do projeto usando o `.env.example` como base:

```text
DB_HOST=localhost
DB_USER=root
DB_PASSWORD=sua_senha_aqui
DB_NAME=smartlibrary
```

O arquivo `.env` não deve ser enviado para o GitHub.

## Banco de Dados

Crie o banco:

```sql
CREATE DATABASE smartlibrary;
USE smartlibrary;
```

Crie as tabelas:

```sql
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

## Como Executar

Depois de configurar o banco e o `.env`, execute:

```bash
python main.py
```

## Status

MVP finalizado com funcionalidades principais de biblioteca e recomendações simples.
