from flask import Flask, jsonify
from gmail_utils import ler_ultima_mensagem
from whatsapp_utils import enviar_para_whatsapp
import sys

app = Flask(__name__)

print("✅ Aplicativo inicializado. Acesse http://localhost:5000")

@app.route('/')
def home():
    print("Acessada a rota raiz")
    return "✅ Bot Gmail → WhatsApp está ativo. Use /enviar para enviar mensagem."

@app.route('/enviar')
def enviar():
    try:
        print("\n🔍 Tentando ler a última mensagem do Gmail...")
        mensagem = ler_ultima_mensagem()
        print(f"📨 Mensagem lida: {mensagem[:100]}..." if mensagem else "❌ Nenhuma mensagem encontrada")
        
        if mensagem:
            print("📤 Enviando mensagem para o WhatsApp...")
            sucesso, resposta = enviar_para_whatsapp(mensagem)
            print(f"✅ Mensagem enviada com sucesso: {resposta}" if sucesso else f"❌ Erro ao enviar mensagem: {resposta}")
            return jsonify({
                'status': 'ok' if sucesso else 'erro',
                'mensagem': mensagem,
                'detalhes': resposta
            })
        else:
            return jsonify({
                'status': 'erro',
                'mensagem': 'Nenhuma mensagem lida do Gmail.'
            })
    except Exception as e:
        print(f"❌ Erro inesperado: {str(e)}", file=sys.stderr)
        return jsonify({
            'status': 'erro',
            'mensagem': f'Erro ao processar a requisição: {str(e)}'
        }), 500

if __name__ == '__main__':
    print("\n🚀 Iniciando servidor Flask...")
    app.run(debug=True, host='0.0.0.0', port=5000)