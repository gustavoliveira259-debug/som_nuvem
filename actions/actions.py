from typing import Any, Text, Dict, List
from rasa_sdk import Action, Tracker
from rasa_sdk.executor import CollectingDispatcher
from rasa_sdk.events import SlotSet

class ActionFornecerSuporte(Action):

    def name(self) -> Text:
        return "action_fornecer_suporte"

    def run(self, dispatcher: CollectingDispatcher,
            tracker: Tracker,
            domain: Dict[Text, Any]) -> List[Dict[Text, Any]]:

        # 1. Recupera o tipo de problema identificado no slot
        tipo_problema = tracker.get_slot("problema")

        # Base de dados simulada (Na vida real, isso seria uma chamada de API ou consulta SQL)
        base_de_dados = {
            "login": "Para recuperar seu acesso, acesse somnanuvem.com/esqueci-senha e digite o e-mail cadastrado.",
            "planos": "Oferecemos o Plano Premium (R$19,90) e o Plano Família (R$29,90). Você pode gerenciar sua assinatura na aba 'Minha Conta' no aplicativo.",
            "tecnico": "Para problemas técnicos, tente limpar o cache do aplicativo nas configurações do seu celular ou reinstalar o app. Certifique-se também de ter espaço livre no dispositivo.",
        }

        # 2 e 3. Lógica de decisão: Fornecer suporte ou encaminhar para humano
        if tipo_problema in base_de_dados:
            solucao = base_de_dados[tipo_problema]
            dispatcher.utter_message(text=f"Entendi que você tem uma dúvida sobre {tipo_problema}. Aqui está o que você pode fazer:\n\n{solucao}")
        else:
            # Se o problema for 'complexo', não estiver na base ou não for reconhecido:
            dispatcher.utter_message(response="utter_transferir_humano")
            
            # Nota: Em um ambiente real, você adicionaria aqui um evento de Handoff
            # como uma chamada de API para a plataforma de Zendesk/Intercom.
            
        # Limpa o slot no final para que o bot não fique "preso" nesse contexto na próxima interação
        return [SlotSet("problema", None)]