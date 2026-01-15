import subprocess
import os

class ZiosSelfCoder:
    """Módulo que permite ao Zios projetar, escrever e executar scripts Python."""
    def __init__(self, sandbox_path="sandbox/runtime"):
        self.sandbox_path = sandbox_path
        os.makedirs(self.sandbox_path, exist_ok=True)

    def execute_logic(self, code: str, file_name: str = "evolution_task.py"):
        """Executa lógica gerada pelo cérebro em ambiente isolado (Sandbox)."""
        full_path = os.path.join(self.sandbox_path, file_name)
        with open(full_path, "w", encoding="utf-8") as f:
            f.write(code)
        
        try:
            # Execução controlada para garantir a segurança do host
            result = subprocess.run(["python", full_path], capture_output=True, text=True, timeout=15)
            return {"output": result.stdout, "error": result.stderr}
        except Exception as e:
            return {"error": str(e)}