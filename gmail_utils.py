import os
from google.oauth2.credentials import Credentials
from google_auth_oauthlib.flow import InstalledAppFlow
from googleapiclient.discovery import build

SCOPES = ['https://www.googleapis.com/auth/gmail.readonly']

def autenticar_gmail():
    print("🔑 Iniciando autenticação do Gmail...")
    creds = None
    if os.path.exists('token.json'):
        print("🔍 Token encontrado, verificando validade...")
        try:
            creds = Credentials.from_authorized_user_file('token.json', SCOPES)
            print("✅ Token válido encontrado")
        except Exception as e:
            print(f"❌ Erro ao carregar token: {e}")
    
    if not creds or not creds.valid:
        print("🔑 Nenhum token válido encontrado, iniciando fluxo de autenticação...")
        try:
            flow = InstalledAppFlow.from_client_secrets_file('credentials.json', SCOPES)
            creds = flow.run_local_server(port=0)
            with open('token.json', 'w') as token:
                token.write(creds.to_json())
            print("✅ Autenticação concluída e token salvo")
        except Exception as e:
            print(f"❌ Erro durante autenticação: {e}")
            raise
    
    return creds

def ler_ultima_mensagem():
    try:
        print("\n📩 Conectando ao Gmail...")
        creds = autenticar_gmail()
        service = build('gmail', 'v1', credentials=creds)

        print("🔍 Buscando últimas mensagens...")
        results = service.users().messages().list(userId='me', maxResults=1).execute()
        messages = results.get('messages', [])

        if not messages:
            print("ℹ️ Nenhuma mensagem encontrada na caixa de entrada")
            return None

        print(f"📨 Mensagens encontradas: {len(messages)}")
        message_id = messages[0]['id']
        print(f"📝 Obtendo detalhes da mensagem ID: {message_id}")
        
        msg = service.users().messages().get(userId='me', id=message_id, format='full').execute()
        
        # Extrair informações importantes da mensagem
        headers = msg.get('payload', {}).get('headers', [])
        subject = next((h['value'] for h in headers if h['name'] == 'Subject'), 'Sem assunto')
        from_email = next((h['value'] for h in headers if h['name'] == 'From'), 'Remetente desconhecido')
        snippet = msg.get('snippet', 'Sem conteúdo')
        
        print(f"📧 Assunto: {subject}")
        print(f"👤 De: {from_email}")
        print(f"📄 Trecho: {snippet[:100]}...")
        
        # Formatar a mensagem para o WhatsApp
        mensagem_formatada = f"📧 Novo e-mail recebido!\n"
        mensagem_formatada += f"👤 De: {from_email}\n"
        mensagem_formatada += f"📌 Assunto: {subject}\n\n"
        mensagem_formatada += f"📄 Conteúdo:\n{snippet}"
        
        return mensagem_formatada
        
    except Exception as e:
        print(f"❌ Erro ao ler mensagens do Gmail: {str(e)}")
        return None
