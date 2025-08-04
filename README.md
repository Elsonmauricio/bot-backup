# Bot Gmail para WhatsApp

Um bot simples que monitora sua caixa de entrada do Gmail e envia notificações de novos e-mails para o WhatsApp.

## 📋 Visão Geral

Este projeto consiste em um servidor web leve que:
1. Acessa sua caixa de entrada do Gmail usando a API do Gmail
2. Lê a mensagem mais recente
3. Envia um resumo da mensagem para um número de WhatsApp especificado

## 🚀 Pré-requisitos

- Python 3.6 ou superior
- Conta do Google (Gmail)
- Conta do WhatsApp
- Google Chrome instalado
- Número de telefone para receber as notificações

## 📥 Instalação

1. **Clone o repositório**
   ```bash
   git clone [URL_DO_SEU_REPOSITORIO]
   cd Bot
   ```

2. **Crie e ative um ambiente virtual**
   ```bash
   python -m venv venv
   venv\Scripts\activate  # Windows
   # ou
   source venv/bin/activate  # Linux/Mac
   ```

3. **Instale as dependências**
   ```bash
   pip install -r requirements.txt
   ```

## 🔐 Configuração do Google Cloud Console

1. Acesse o [Google Cloud Console](https://console.cloud.google.com/)
2. Crie um novo projeto
3. Ative a API do Gmail
4. Vá para "APIs e Serviços" > "Credenciais"
5. Crie credenciais OAuth 2.0 (Tipo: Aplicativo para computador)
6. Faça o download do arquivo JSON e renomeie para `credentials.json`
7. Mova o arquivo para a pasta do projeto
8. Adicione seu e-mail como usuário de teste em "Tela de Permissão OAuth"

## ⚙️ Configuração do WhatsApp

1. Abra o WhatsApp Web no Google Chrome: https://web.whatsapp.com
2. Faça login com sua conta
3. Mantenha esta aba aberta enquanto o bot estiver em execução

## 🛠️ Configuração do Projeto

1. **Edite o arquivo `whatsapp_utils.py`**
   - Altere o número de telefone padrão para o seu número:
   ```python
   def enviar_para_whatsapp(mensagem, numero='+351967711770'):
   ```

## 🚀 Como Usar

1. **Inicie o servidor**
   ```bash
   python app.py
   ```

2. **Acesse no navegador**
   - Página inicial: http://localhost:5000
   - Para testar o envio: http://localhost:5000/enviar

3. **Na primeira execução**
   - Você será redirecionado para fazer login no Google
   - Conceda as permissões necessárias
   - Um arquivo `token.json` será criado automaticamente

## 📁 Estrutura do Projeto

- `app.py` - Aplicativo principal (servidor Flask)
- `gmail_utils.py` - Funções para acessar o Gmail
- `whatsapp_utils.py` - Funções para enviar mensagens pelo WhatsApp
- `requirements.txt` - Dependências do projeto
- `credentials.json` - Credenciais do Google (não versionado)
- `token.json` - Token de autenticação (gerado automaticamente)

## 🔍 Solução de Problemas

### Erro de autenticação do Google
- Verifique se o arquivo `credentials.json` está na pasta correta
- Confirme se você adicionou seu e-mail como usuário de teste
- Exclua o arquivo `token.json` e tente novamente

### WhatsApp não envia mensagens
- Certifique-se de que o WhatsApp Web está aberto no Chrome
- Verifique se você está logado corretamente
- Confira se o número de telefone está no formato internacional correto

### Erros comuns
- **Módulo não encontrado**: Execute `pip install -r requirements.txt`
- **Chrome não encontrado**: Instale o Google Chrome
- **Erro 403**: Verifique as permissões no Google Cloud Console

## 📝 Licença

Este projeto está licenciado sob a licença MIT - veja o arquivo [LICENSE](LICENSE) para detalhes.

## 👥 Contribuição

Contribuições são bem-vindas! Sinta-se à vontade para abrir issues e enviar pull requests.

## 📬 Contato

Seu Nome - [@seu_twitter](https://twitter.com/seu_twitter)

Link do Projeto: [https://github.com/seu-usuario/bot-gmail-whatsapp](https://github.com/seu-usuario/bot-gmail-whatsapp)
