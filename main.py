import sys
import os
import asyncio
import socket
import logging

# --- TARS SYSTEM LOGGING SETUP ---
logging.basicConfig(
    level=logging.INFO,
    format='%(asctime)s - %(name)s - %(levelname)s - %(message)s',
    handlers=[logging.StreamHandler()]
)
logger = logging.getLogger("TARS_BOOT")

# --- TARS SYSTEM PATH FIX ---
sys.path.append(os.path.dirname(os.path.abspath(__file__)))
# ----------------------------

from nicegui import ui, app
from core.config import settings
from core.database.mongo_manager import mongo_db
from core.ui.chat_interface import ChatInterface
from core.rag_pipeline import tars_archive  # NEW IMPORT: To access the RAG engine

# --- NETWORK HELPER ---
def get_local_ip():
    """Detects the machine's local network IP for mobile access."""
    try:
        s = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)
        s.connect(("8.8.8.8", 80))
        ip = s.getsockname()[0]
        s.close()
        return ip
    except Exception as e:
        logger.warning(f"Network Discovery Failed: {e}")
        return "127.0.0.1"

# --- STARTUP SEQUENCE ---
@app.on_startup
async def startup():
    logger.info("Initiating TARS Startup Sequence...")
    
    # 1. Connect to Memory (MongoDB)
    try:
        await mongo_db.connect()
        logger.info("Memory Core (MongoDB): CONNECTED")
    except Exception as e:
        logger.critical(f"Memory Core Connection FAILED: {e}")
    
    # 2. Initialize RAG Storage & Auto-Ingest
    try:
        upload_dir = settings.BASE_DIR / "uploads"
        if not upload_dir.exists():
            upload_dir.mkdir(parents=True, exist_ok=True)
            logger.info(f"Storage System: INITIALIZED ({upload_dir})")
        else:
            logger.info(f"Storage System: ONLINE ({upload_dir})")
            
            # --- AUTO-INGESTION PROTOCOL ---
            # Scans the folder for existing files and re-learns them
            logger.info("Initiating Archive Synchronization...")
            files = [f for f in os.listdir(upload_dir) if f.endswith(('.pdf', '.txt'))]
            
            if files:
                print(f"   📄 Found {len(files)} documents in archive cache.")
                for filename in files:
                    file_path = upload_dir / filename
                    try:
                        # Re-ingest the file into RAM
                        num_chunks = tars_archive.ingest_file(str(file_path), filename)
                        if num_chunks:
                            print(f"      ✅ Re-indexed: {filename} ({num_chunks} segments)")
                        else:
                            print(f"      ⚠️  Skipped (Empty): {filename}")
                    except Exception as ingest_err:
                        logger.error(f"Failed to ingest {filename}: {ingest_err}")
                print(f"   ✅ Knowledge Base Restored.")
            else:
                print("   ℹ️  Archive is empty. No documents to restore.")
            # -------------------------------

    except Exception as e:
        logger.error(f"Storage System FAILED: {e}")

    # 3. Display Mobile Connection Info
    ip = get_local_ip()
    print("\n" + "="*60)
    print(f"📡 TARS REMOTE LINK ESTABLISHED")
    print(f"   To access TARS from your phone, enter this URL:")
    print(f"   👉 http://{ip}:8080")
    print("="*60 + "\n")

# --- MAIN PAGE ENTRY POINT ---
@ui.page('/')
async def main_page():
    # 1. Robust CSS Loading
    try:
        css_path = os.path.join('core', 'ui', 'styles.css')
        if os.path.exists(css_path):
            with open(css_path, 'r') as f:
                ui.add_css(f.read())
        else:
            logger.warning(f"Style definition not found at {css_path}")
    except Exception as e:
        logger.error(f"Failed to load CSS: {e}")
        ui.notify("Visual System Warning: Stylesheet failed to load", type='warning')

    # 2. Initialize Interface with Error Guardrails
    try:
        # Instantiate the Chat Interface logic
        chat = ChatInterface()
        
        # Build the Layout
        chat.build_ui()
        
        # Load History from DB
        await chat.initialize()
        
    except Exception as e:
        logger.critical(f"Interface Initialization FAILED: {e}")
        with ui.column().classes('w-full h-screen items-center justify-center bg-black text-red-500'):
            ui.icon('error', size='4em')
            ui.label('CRITICAL SYSTEM FAILURE').classes('text-2xl font-bold')
            ui.label(f'Error Code: {str(e)}').classes('font-mono bg-gray-900 p-2 rounded')
            ui.label('Check terminal for detailed logs.').classes('text-gray-500 mt-2')
            ui.button('ATTEMPT SYSTEM RESTART', on_click=lambda: ui.open('/')).props('color=red flat')

if __name__ in {"__main__", "__mp_main__"}:
    print(f"Booting {settings.APP_NAME}...")
    
    ui.run(
        title=settings.APP_NAME, 
        dark=True, 
        port=8080, 
        host='0.0.0.0',
        storage_secret='tars-secure-key-v1' 
    )