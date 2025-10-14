# src/core/pet.py

import time

class Tamaghost:
    def __init__(self, name="Tamaghost"):
        self.name = name
        # Atributos básicos (Níveis de 0 a 100)
        self.hunger = 80  # Fome (Cai se não alimentar)
        self.sleep = 80   # Sono (Cai se não deixar dormir)
        self.fun = 80     # Diversão (Cai se não brincar)
        
        # O diferencial: Ambição (Afeta a taxa de aprendizado/decadência)
        self.ambition = 50 
        
        # Estado de vida
        self.is_alive = True
        self.evolution_stage = 1 # 1: Ovo, 2: Jovem, 3: Dominador (ou Ghost!)
        
        # Controle de Tempo (Para decadência automática)
        self.last_update_time = time.time()

    # --- Métodos de Ação ---

    def feed(self):
        """Aumenta a fome, mas pode diminuir a ambição se for demais!"""
        if self.is_alive:
            self.hunger = min(100, self.hunger + 20)
            self.ambition = max(0, self.ambition - 5)
            # Retorno para feedback na UI
            return f"{self.name} devorou tudo. Está satisfeito (e um pouco menos focado)."

    def sleep_mode(self):
        """Restaura o sono e um pouco de ambição (sonhos de dominação!)."""
        if self.is_alive:
            self.sleep = 100
            self.ambition = min(100, self.ambition + 10)
            return f"{self.name} dormiu profundamente. Sonhou com planos malignos."
        
    def play(self):
        """Aumenta diversão e a Ambição (energia renovada!)."""
        if self.is_alive:
            self.fun = min(100, self.fun + 25)
            self.ambition = min(100, self.ambition + 5)
            return f"{self.name} brincou e agora está cheio de ideias malucas!"

    # --- Lógica de Decadência e Morte ---
    
    def update_status(self):
        """Chamado no loop principal para simular a passagem do tempo."""
        current_time = time.time()
        time_elapsed = current_time - self.last_update_time

        # Se passou tempo suficiente (ex: 10 segundos)
        if time_elapsed >= 10: 
            # Decadência dos atributos
            self.hunger = max(0, self.hunger - 10) 
            self.sleep = max(0, self.sleep - 10)
            self.fun = max(0, self.fun - 10)
            
            # A ambição também pode cair se as necessidades básicas estiverem baixas!
            if self.hunger < 30 or self.sleep < 30:
                self.ambition = max(0, self.ambition - 5) 
            
            self.last_update_time = current_time

            self.check_if_dead()
            
    def check_if_dead(self):
        """Verifica se algum atributo crítico chegou a zero."""
        if self.hunger == 0 or self.sleep == 0 or self.fun == 0:
            self.is_alive = False
            self.evolution_stage = 0 # 0 = Tamaghost (Fantasma)
            return True
        return False

    def get_status(self):
        """Retorna o status atual para ser exibido na UI."""
        status = {
            "name": self.name,
            "hunger": self.hunger,
            "sleep": self.sleep,
            "fun": self.fun,
            "ambition": self.ambition,
            "is_alive": self.is_alive,
            "stage": self.evolution_stage
        }
        return status