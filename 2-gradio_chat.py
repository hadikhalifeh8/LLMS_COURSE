import gradio as gr
import openai

client = openai.OpenAI(
    base_url="http://localhost:11434/v1",
    api_key="nonkeyneede",   
)


def chat_with_model(history, new_message):
    messages = [{"role" : "system", "content" : "you are a helpfull assistant."}]
    for user_messages, assistant_response in history:
        messages.append({"role":"user", "content" : user_messages})
        messages.append({"role": "assistant", "content" : assistant_response})
        
    messages.append({"role" : "user", "content": new_message})
    
    response = client.chat.completions.create(
        model = "phi:latest",
        temperature=0.3,
        messages= messages
    )
    
    assistant_message = response.choices[0].message.content
    history.append(new_message, assistant_message)
    
    return history, ""
    
    
    

def gradio_chat_app():
    with gr.Blocks() as app:
        gr.Markdown("#ollama Phi Model Interface"),
        gr.Markdown("#chat with Phi Model on a conversation format.")
        
        chatbot = gr.Chatbot(label="Chat Interface")
        user_input = gr.Textbox(label="your message", placeholder="Type Somthing ...", lines=1)
        send_button  = gr.Button("send")
        
        
        def clear_chat():
            return [], ""
        
        clear_button = gr.Button("Clear Chat")
        
        
        send_button.click(
            fn = chat_with_model,
            inputs=[chatbot, user_input],
            outputs=[chatbot, user_input]
        )
        
        
        clear_button.click(
            fn = clear_chat,
            inputs=[],
            outputs=[chatbot, user_input]
            
        )
        
        return app
    
    
    
if __name__ == "__main__":
    app = gradio_chat_app()
    app.launch()
        
        
   
        