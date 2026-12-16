import os

from dotenv import load_dotenv

load_dotenv()
check_count = 0
total_checks = 3

def updateProgress():
    global check_count
    check_count+=1
    progress = int((check_count/total_checks)*100)
    os.system('cls' if os.name == 'nt' else 'clear')    
    print(f'checking setup... {progress}%')
    

def checkSetup():
    print(f'checking setup [{check_count}/{total_checks}]')
    # 3 checks
    for name in ["GEMINI_API_KEY", "FIRECRAWL_API_KEY","GEMINI_MODEL"]:
        if not os.getenv(name):
            raise RuntimeError(f"Missing {name}. Check your .env file.")
        updateProgress()





