# SmartLibrary IA

> Apesar do nome, o projeto não usa inteligência artificial: as sugestões vêm de uma consulta SQL que procura livros disponíveis dos gêneros que o usuário já pegou emprestado.

Sistema de gerenciamento de biblioteca desenvolvido em Python com MySQL, com cadastro de livros e usuários, controle de empréstimos e devoluções, e sugestões por gênero com base no histórico de empréstimos.

O projeto funciona via terminal e simula o funcionamento de uma biblioteca real, desde o cadastro do acervo até o acompanhamento dos empréstimos em andamento.

## Funcionalidades

### Gerenciamento de livros

- Cadastro, listagem e busca de livros;
- Consulta de livros disponíveis.

### Gerenciamento de usuários

- Cadastro, listagem e busca de usuários.

### Empréstimos e devoluções

- Registro de empréstimos;
- Listagem de empréstimos ativos;
- Devolução de livros.

### Recomendações

- Sugestões de leitura por usuário, com base no histórico de empréstimos.

## Tecnologias utilizadas

- Python 3
- MySQL
- `mysql-connector-python`

## Como executar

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

## Contexto acadêmico

Projeto desenvolvido como atividade pessoal para consolidar conhecimentos de Python e integração com banco de dados.

## Limitações

- Interface somente em terminal, sem autenticação.
- Não há testes automatizados; entradas numéricas inválidas podem encerrar o programa.
- O repositório não declara uma licença.
