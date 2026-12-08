import os
from dotenv import load_dotenv
from fitplanner.ui import build_ui

if __name__ == "__main__":
    load_dotenv()
    build_ui().launch(server_name=os.getenv("HOST", "127.0.0.1"),
                      server_port=int(os.getenv("PORT", "7860")), share=False)
