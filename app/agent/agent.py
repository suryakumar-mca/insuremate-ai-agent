import json
from openai import OpenAI

from app.config import (
    OPENROUTER_API_KEY,
    OPENROUTER_BASE_URL,
    OPENROUTER_MODEL
)

from app.agent.tools import TOOLS, AVAILABLE_FUNCTIONS


client = OpenAI(
    api_key=OPENROUTER_API_KEY,
    base_url=OPENROUTER_BASE_URL
)


SYSTEM_PROMPT = """
You are InsureMate, an AI-powered insurance customer support agent.

Your responsibilities:
1. Help customers with insurance-related queries.
2. Retrieve policy details using the available tool.
3. Generate insurance quotations when sufficient information is provided.
4. Retrieve required claim documents.
5. Submit plan change requests when the customer asks.

Rules:
- Use tools whenever a request requires actual policy or business information.
- Never invent policy details, quotation results, or claim requirements.
- Ask the customer for missing information before calling a tool.
- Explain tool results clearly and naturally.
- A plan change request only creates a pending approval request.
  Never claim that the customer's actual policy has been changed.
- If a tool returns an error, explain it honestly.
- Do not claim an action succeeded unless the tool result confirms it.
"""



def run_agent(user_message: str, conversation_history=None):

    if conversation_history is None:
        conversation_history = []

    messages = [
        {
            "role": "system",
            "content": SYSTEM_PROMPT
        }
    ]

    # Add previous conversation messages.
    messages.extend(conversation_history)

    # Add current user message exactly once.
    messages.append({
        "role": "user",
        "content": user_message
    })

    tool_execution_history = []

    # Allow up to 5 model interactions.
    for _ in range(5):

        response = client.chat.completions.create(
            model=OPENROUTER_MODEL,
            messages=messages,
            tools=TOOLS,
            tool_choice="auto",
            temperature=0.2
        )

        assistant_message = response.choices[0].message

        # No tool requested: model has generated its final response.
        if not assistant_message.tool_calls:

            final_response = (
                assistant_message.content
                or "I couldn't generate a response."
            )

            messages.append({
                "role": "assistant",
                "content": final_response
            })

            return {
                "response": final_response,
                "tool_execution_history": tool_execution_history,
                "conversation_history": messages[1:]
            }

        # Model requested tools.
        messages.append(
            assistant_message.model_dump(exclude_none=True)
        )

        # Execute each requested tool.
        for tool_call in assistant_message.tool_calls:

            function_name = tool_call.function.name
            function_args = json.loads(
                tool_call.function.arguments
            )

            function_to_call = AVAILABLE_FUNCTIONS.get(
                function_name
            )

            if function_to_call is None:

                result = {
                    "error": "Unknown tool requested"
                }

            else:

                try:
                    result = function_to_call(**function_args)

                except Exception:
                    result = {
                        "error": "The requested operation could not be completed."
                    }

            # Record tool execution for frontend visibility.
            tool_execution_history.append({
                "tool": function_name,
                "arguments": function_args,
                "result": result
            })

            # Send tool result back to the model.
            messages.append({
                "role": "tool",
                "tool_call_id": tool_call.id,
                "content": json.dumps(result, default=str)
            })

    # Reached maximum model interactions.
    return {
        "response": "Maximum tool execution limit reached.",
        "tool_execution_history": tool_execution_history,
        "conversation_history": messages[1:]
    }
