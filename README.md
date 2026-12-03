# Projeto de atividades diárias 
**Integrantes:** Marcos Vinicius<br>
**Tema do trabalho:** Desenvolvimento de um site, com front end e back end
que ajude na organização dos afazeres do dia a dia<br>
**Nome da equipe:** NIT(Notes, Ideas & Tasks)<br>

## Tecnologias utilizadas

Para o desenvolvimento do projeto NIT (Notes, Ideas & Tasks), foram utilizadas algumas tecnologias responsáveis tanto pela parte visual do site quanto pelo seu funcionamento. O HTML e o CSS ficaram responsáveis pelo front-end do projeto, sendo o HTML utilizado para a estruturação das páginas, como os formulários, os botões e a listagem das notas, enquanto o CSS foi utilizado para a estilização desses elementos. Além disso, para o desenvolvimento do back-end, foi utilizado o Python junto com o Flask, um framework que possibilita a criação de rotas, o recebimento dos dados por meio dos formulários e o processamento dos mesmos. Para o armazenamento das informações, foi utilizado o MySQL, um sistema gerenciador de banco de dados relacional, juntamente com as bibliotecas SQLAlchemy e PyMySQL, que possibilitam a comunicação entre o Python e o banco de dados, permitindo a inserção e a consulta dos dados por meio dos comandos SQL. Contudo, para que os dados consultados no banco fossem apresentados de maneira dinâmica no HTML, foi utilizado o Jinja2, que possibilita a utilização de variáveis, estruturas condicionais e laços de repetição dentro dos arquivos HTML. Por fim, foram utilizados o Git e o GitHub para o versionamento do código, o acompanhamento das alterações realizadas durante o desenvolvimento e a disponibilização pública do projeto.

## Como funciona o projeto 

O funcionamento do projeto NIT (Notes, Ideas & Tasks) começa pela página inicial, na qual são apresentadas a proposta do projeto e as opções de navegação pelo site. Inicialmente, o usuário precisa realizar o seu cadastro por meio de um formulário, no qual são solicitados o seu e-mail e a sua senha. Esses dados são enviados para uma rota do Flask por meio do método POST, sendo realizada uma consulta no banco de dados para verificar se o usuário já possui um cadastro. Caso não possua, os seus dados são armazenados na tabela `tb_usuario`. Além disso, foi utilizado o recurso de sessões do Flask, que possibilita manter a identificação do usuário durante a sua navegação pelo site. Na página de registro de notas, o usuário pode escrever os seus afazeres, atividades, trabalhos e ideias, que são enviados para outra rota do Flask e armazenados na tabela `tb_notas`, juntamente com o e-mail do usuário, utilizado como chave estrangeira para estabelecer uma relação entre as duas tabelas. Por fim, na página de listagem, é realizada uma consulta no banco de dados por meio do comando SELECT, utilizando o e-mail presente na sessão para filtrar as notas associadas ao usuário. Os dados retornados são armazenados em uma lista e enviados para o HTML por meio do `render_template()`, sendo utilizado um laço de repetição do Jinja2 para apresentar cada uma das notas de maneira dinâmica e organizada. Contudo, como o projeto ainda está no começo, existem algumas melhorias que precisam ser realizadas, principalmente na parte de autenticação e segurança dos dados dos usuários.

## Video de apresentação

[video](https://youtu.be/oAalzV87ut8)
