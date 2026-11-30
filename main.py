import os
from crewai import Agent, Crew, Process, Task

# Ensure your LLM API key is set in your environment variables
# os.environ["OPENAI_API_KEY"] = "your-api-key-here"

# 1. Define the Agent
email_writer = Agent(
    role="Client Relations Specialist",
    goal="Write concise, warm, and professional thank-you emails to clients.",
    backstory=(
        "You are an experienced client success manager known for building strong "
        "relationships through clear, genuine, and polite communication."
    ),
    verbose=True,
    allow_delegation=False,
)

# 2. Define the Task with human_input=True
write_thank_you_task = Task(
    description=(
        "Write a short thank-you email to {client_name} for {reason}. "
        "Keep it under 150 words, maintain a warm yet professional tone, "
        "and include a clear subject line."
    ),
    expected_output="A complete email draft with a subject line, greeting, body, and sign-off.",
    agent=email_writer,
    human_input=True,  # Pauses execution to ask for your review/feedback
)

# 3. Assemble the Crew
crew = Crew(
    agents=[email_writer],
    tasks=[write_thank_you_task],
    process=Process.sequential,
    verbose=True,
)

# 4. Run the Crew
if __name__ == "__main__":
    inputs = {
        "client_name": "Alex Rivera",
        "reason": "renewing their annual software subscription and providing helpful product feedback",
    }

    result = crew.kickoff(inputs=inputs)

    print("\n--- FINAL APPROVED EMAIL ---")
    print(result)