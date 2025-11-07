Phibi IA - Chatbot Inteligente com Tkinter

Objetivo do Projeto
O Phibi IA é uma aplicação desktop desenvolvida em Python utilizando a biblioteca Tkinter, que simula um chatbot inteligente semelhante ao ChatGPT. O projeto foi criado com foco em interfaces gráficas modernas, login com autenticação local, modo escuro e claro, ícones personalizados e respostas automáticas sobre temas de Tecnologia da Informação.

Funcionalidades Principais
A aplicação possui uma tela de login com campos para usuário e senha. As credenciais são validadas com base em variáveis definidas no próprio código. Caso o login seja válido, o usuário é direcionado para a tela principal do chat; se for inválido, uma mensagem de erro é exibida.

Na tela principal do chat há uma caixa de conversa com rolagem, um campo para digitar mensagens e botões de controle. O botão Enviar envia a mensagem e gera uma resposta automática do chatbot. O botão Limpar apaga o histórico da conversa. O botão Alternar Tema permite alternar entre modo claro e modo escuro. Cada mensagem exibida mostra o nome do usuário e do chatbot antes do texto, e pode incluir ícones caso os arquivos de imagem estejam disponíveis.

A inteligência artificial utilizada é local e responde apenas sobre temas de desenvolvimento e tecnologia, como Python, HTML, CSS, Java, Tkinter, API, banco de dados e SQL. Caso o usuário pergunte algo fora desses temas, a resposta padrão informa que o chatbot só pode responder sobre assuntos de Desenvolvimento de Sistemas. As respostas são exibidas com um pequeno atraso de um segundo, simulando o tempo de raciocínio de uma IA real.

Tecnologias Utilizadas
O projeto foi desenvolvido em Python 3 e utiliza a biblioteca Tkinter para a criação da interface gráfica. A biblioteca Pillow (PIL) é utilizada para exibir ícones e imagens. As bibliotecas threading e time são utilizadas para controle do tempo e para executar respostas simultaneamente, sem travar a interface.

Instalação e Execução
Para executar o projeto é necessário ter o Python 3.8 ou superior instalado no computador. As dependências podem ser instaladas com o comando pip install pillow. A biblioteca Tkinter já vem instalada por padrão no Python. Após instalar as dependências, basta abrir o terminal, acessar a pasta do projeto e executar o comando python phibi_chat.py.

As credenciais de acesso padrão são:
Usuário: Bianca
Senha: 1234

Interface do Sistema
O sistema possui três telas principais. A primeira é a tela de login, onde o usuário insere suas credenciais. A segunda é a tela principal do chat em modo claro, com fundo branco e textos escuros. A terceira é a versão em modo escuro, com fundo preto e textos claros. O design é simples, intuitivo e segue boas práticas de usabilidade e acessibilidade.

Estrutura do Projeto
O projeto é composto pelos seguintes arquivos e pastas:

phibi_chat.py: código principal da aplicação.

user_icon.png: ícone do usuário.

bot_icon.png: ícone do chatbot.

Prints página inicial: 
<img width="440" height="415" alt="image" src="https://github.com/user-attachments/assets/9a4c022f-dc0e-440c-9ff0-bb6a3fe6aa9e" />

Pint página do chat-bot no tema claro: 
<img width="480" height="422" alt="image" src="https://github.com/user-attachments/assets/a81133c8-0af4-4c24-8847-31dcfb97d7c9" />

Print página do chat-bot no tema escuro:
<img width="480" height="427" alt="image" src="https://github.com/user-attachments/assets/ad4c4be0-a124-4852-833e-de1b4c8292ff" />



