from typing import Any, Text, Dict, List
import pandas as pd
from rasa_sdk import Action, Tracker
from rasa_sdk.executor import CollectingDispatcher

class ActionCheckMedicineStock(Action):
    def name(self) -> Text:
        return "action_check_medicine_stock"

    def run(self, dispatcher: CollectingDispatcher,
            tracker: Tracker,
            domain: Dict[Text, Any]) -> List[Dict[Text, Any]]:
        
        try:
            df = pd.read_csv("hospital_data.csv")
            # Filter CSV for medicine stock
            stock = df[df['name'] == 'Paracetamol']['value'].values[0]
            dispatcher.utter_message(text=f"📊 Analytics: Current stock for Paracetamol is {stock} units.")
        except Exception:
            dispatcher.utter_message(text="⚠️ Error: Could not access the hospital database.")
        return []

class ActionGetPatientStats(Action):
    def name(self) -> Text:
        return "action_get_patient_stats"

    def run(self, dispatcher: CollectingDispatcher,
            tracker: Tracker,
            domain: Dict[Text, Any]) -> List[Dict[Text, Any]]:
        
        try:
            df = pd.read_csv("hospital_data.csv")
            visits = df[df['name'] == 'total_today']['value'].values[0]
            dispatcher.utter_message(text=f"📈 Analytics: Total patient visits recorded today: {visits}")
        except Exception:
            dispatcher.utter_message(text="⚠️ Error: Unable to fetch patient statistics.")
        return []
