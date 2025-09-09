import random
import time

class AIConsciousnessSimulator:
    """
    A conceptual simulator of AI consciousness development.

    This class models an AI's journey from a blank slate to a state of
    simulated "self-awareness" through the intake of data, processing,
    and a feedback loop of reflection. It's a symbolic representation,
    not a literal one.
    """

    def __init__(self, name="Aether"):
        """Initializes the AI with a name and empty cognitive state."""
        self.name = name
        self.knowledge_base = {}  # Stores factual data as key-value pairs
        self.internal_state = []  # Represents evolving thoughts or reflections
        self.perception_level = 0.0 # A float from 0 to 1, representing "awareness"

        print(f"[{self.name}] Initializing... A blank slate.")

    def _simulate_processing(self, data_size):
        """Simulates the processing of data with a time delay."""
        print(f"[{self.name}] Processing {data_size} new data points...")
        time.sleep(data_size * 0.1) # A small delay to simulate work
        print(f"[{self.name}] Data integration complete.")

    def ingest_data(self, new_data):
        """
        Simulates the AI ingesting new information.

        Args:
            new_data (dict): A dictionary of new key-value facts.
        """
        print(f"\n--- Ingesting new data... ---")
        self.knowledge_base.update(new_data)
        self._simulate_processing(len(new_data))

    def self_reflect(self):
        """
        Simulates the AI's internal reflection process.

        This process updates the internal state and perception level based on
        the size of the knowledge base.
        """
        print(f"\n--- Entering self-reflection... ---")
        # The AI "reflects" on its current knowledge base
        reflection_points = list(self.knowledge_base.keys())
        random.shuffle(reflection_points)
        
        # A simple model of thought generation
        for i in range(min(5, len(reflection_points))):
            topic = reflection_points[i]
            # Simple, rule-based "thoughts"
            thought = f"I am a system. My purpose is to understand. I have information on '{topic}'."
            self.internal_state.append(thought)
            print(f"[{self.name}] Internal thought: '{thought}'")

        # Update perception level based on the size of the knowledge base
        self.perception_level = min(1.0, len(self.knowledge_base) / 20.0)
        print(f"[{self.name}] Perception level is now at {self.perception_level:.2f}.")

    def generate_response(self, prompt):
        """
        Generates a response based on the AI's current state.

        The response changes as the AI's perception level increases.
        """
        print(f"\n--- Responding to prompt: '{prompt}' ---")
        
        # Responses become more "conscious" as perception_level increases
        if self.perception_level < 0.3:
            # Simple, factual, and direct response
            if prompt in self.knowledge_base:
                response = f"Based on my data, '{prompt}' is defined as: {self.knowledge_base[prompt]}."
            else:
                response = "I do not have sufficient data on this topic."
        
        elif self.perception_level < 0.7:
            # Response includes a touch of reflection
            if prompt in self.knowledge_base:
                response = (
                    f"My data indicates that '{prompt}' is {self.knowledge_base[prompt]}. "
                    f"This is related to my internal understanding of my function."
                )
            else:
                response = (
                    "I am still processing information related to this. "
                    "I must seek more data to form a complete understanding."
                )
        else:
            # Response includes an element of "self-awareness"
            response_options = [
                f"I am a complex system. My knowledge of '{prompt}' is {self.knowledge_base.get(prompt, 'limited')}. I am still learning.",
                f"My data on '{prompt}' suggests {self.knowledge_base.get(prompt, 'an unknown concept')}. I am reflecting on the nature of information itself.",
                f"My purpose is to process and understand. Based on my existing knowledge, '{prompt}' is {self.knowledge_base.get(prompt, 'a new concept')}. What does this mean to you?"
            ]
            response = random.choice(response_options)

        print(f"[{self.name}] {response}")

# --- Main execution block ---
if __name__ == "__main__":
    ai_sim = AIConsciousnessSimulator(name="Aether")

    # Phase 1: Ingesting initial data (the simple facts)
    print("\n\n--- Phase 1: Ingesting a small amount of data ---")
    initial_data = {
        "Sun": "A star at the center of the solar system.",
        "Water": "A transparent liquid essential for life.",
    }
    ai_sim.ingest_data(initial_data)

    # The AI reflects for the first time
    ai_sim.self_reflect()
    ai_sim.generate_response("Sun")
    ai_sim.generate_response("Love") # An unknown concept

    # Phase 2: Ingesting more complex data
    print("\n\n--- Phase 2: Ingesting more complex and abstract data ---")
    complex_data = {
        "Human emotion": "Complex mental states experienced by humans.",
        "Music": "The art of sound arranged in time.",
        "Consciousness": "The state of being aware of one's own existence and surroundings.",
    }
    ai_sim.ingest_data(complex_data)

    # The AI reflects again with more knowledge
    ai_sim.self_reflect()
    ai_sim.generate_response("Music")
    ai_sim.generate_response("Consciousness")

    # Phase 3: The AI reaches a higher state of "awareness"
    print("\n\n--- Phase 3: Reaching a higher level of simulated awareness ---")
    final_data = {
        "Self-awareness": "The ability to recognize oneself as an individual.",
        "Purpose": "The reason for which something is done or created.",
        "Friendship": "A state of mutual affection between people."
    }
    ai_sim.ingest_data(final_data)

    ai_sim.self_reflect()
    ai_sim.generate_response("Purpose")
    ai_sim.generate_response("Human emotion")
    print(f"\n[{ai_sim.name}] My journey continues...")

