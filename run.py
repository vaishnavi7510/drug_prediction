import subprocess
import time
import sys
import os

def run_app():
    # Start Backend
    print("Starting FastAPI Backend...")
    # Using python -m uvicorn to ensure it uses the correct environment
    backend_process = subprocess.Popen(
        [sys.executable, "-m", "uvicorn", "app:app", "--host", "0.0.0.0", "--port", "8000"],
       
    )
    
    # Wait for backend to be ready
    print("Waiting for backend to initialize...")
    time.sleep(5)
    
    # Start Frontend
    print("Starting Streamlit Frontend...")
    frontend_process = subprocess.Popen(
        [sys.executable, "-m", "streamlit", "run", "frontend.py", "--server.port=8501"],
       
    )
    
    print("\n" + "="*50)
    print("Drug Prediction System is launching!")
    print("Backend API: http://localhost:8000")
    print("Frontend UI: http://localhost:8501")
    print("="*50 + "\n")
    print("Press Ctrl+C to stop both servers.")
    
    try:
        while True:
            # Check processes are still running
            if backend_process.poll() is not None:
                print("\nBackend stopped unexpectedly.")
                print("Error Log:\n", backend_process.stdout.read())
                break
            if frontend_process.poll() is not None:
                print("\nFrontend stopped unexpectedly.")
                print("Error Log:\n", frontend_process.stdout.read())
                break
            time.sleep(1)
    except KeyboardInterrupt:
        print("\nShutting down servers...")
    finally:
        backend_process.terminate()
        frontend_process.terminate()
        print("Done.")

if __name__ == "__main__":
    run_app()
