import pywhatkit as kit
import datetime
import time
import sys

def enviar_para_whatsapp(mensagem, numero='+351967711770'):
    try:
        print("\n📱 Preparando para enviar mensagem para o WhatsApp...")
        print(f"📞 Número de destino: {numero}")
        
        # Obter a hora atual
        agora = datetime.datetime.now()
        hora = agora.hour
        minuto = agora.minute + 1  # Enviar no próximo minuto
        
        print(f"⏰ Agendando envio para: {hora:02d}:{minuto:02d}")
        
        # Enviar a mensagem
        print("🔄 Iniciando envio...")
        kit.sendwhatmsg(
            phone_no=numero,
            message=mensagem,
            time_hour=hora,
            time_min=minuto,
            wait_time=20,  # Aumentar o tempo de espera
            tab_close=True,
            close_time=5
        )
        
        print("✅ Mensagem agendada com sucesso!")
        return True, f"Mensagem agendada para {numero} às {hora:02d}:{minuto:02d}"
        
    except Exception as e:
        print(f"❌ Erro ao enviar mensagem: {str(e)}", file=sys.stderr)
        
        # Verificar erros comuns
        if "Chrome not found" in str(e):
            print("ℹ️ Dica: O Chrome não está instalado ou não está no PATH")
        elif "browser is not installed" in str(e):
            print("ℹ️ Dica: Navegador não encontrado. Instale o Chrome")
        elif "Could not log you into Whatsapp" in str(e):
            print("ℹ️ Dica: Não foi possível fazer login no WhatsApp Web")
            print("1. Acesse https://web.whatsapp.com no Chrome")
            print("2. Faça login manualmente")
            print("3. Mantenha a aba do WhatsApp Web aberta")
        
        return False, str(e)
