import os
import logging
from supabase import create_client, Client

logger = logging.getLogger(__name__)

class DatabaseHandler:
    def __init__(self):
        url = os.environ.get("SUPABASE_URL")
        key = os.environ.get("SUPABASE_SERVICE_KEY")
        
        if not url or not key:
            raise ValueError("❌ Faltan las credenciales de Supabase en .env")
            
        self.supabase: Client = create_client(url, key)

    def save_daily_dilemma(self, team: str, date: str, content: dict):
        """Guarda los dilemas en Supabase. Si ya existe, actualiza (upsert)."""
        data = {
            "date": date,
            "team": team,
            "content": content
        }
        
        try:
            # upsert=True actualiza si coincide la restricción única (fecha + equipo)
            response = self.supabase.table("daily_dilemmas").upsert(data).execute()
            logger.info(f"✅ Guardado en DB: {team} ({date})")
            return response
        except Exception as e:
            logger.error(f"❌ Error guardando en Supabase: {e}")
            return None