from dotenv import load_dotenv
from langchain_openai import ChatOpenAI
from langchain_core.runnables import RunnableLambda

from search import search_prompt

load_dotenv(override=True)

def main():
    # Inicializa a LLM
    llm = ChatOpenAI(model="gpt-4o-mini", temperature=0)
    
    # Cria uma função que formata o prompt usando search_prompt
    def formatar_prompt(pergunta: str) -> str:
        print(f"Pergunta: {pergunta}")
        prompt_formatado = search_prompt(question=pergunta)
        print(f"Prompt formatado: {prompt_formatado}")
        return prompt_formatado
    
    # Cria o chain: pergunta -> formatar_prompt -> llm
    chain = RunnableLambda(formatar_prompt) | llm
    
    # Solicita a pergunta do usuário via terminal
    pergunta = input("Digite sua pergunta: ")
    
    if not pergunta.strip():
        print("Pergunta vazia. Encerrando...")
        return
    
    # Executa o chain com a pergunta do usuário
    resposta = chain.invoke(pergunta)
    
    # Exibe a resposta
    print("\nResposta:")
    print(resposta.content)

if __name__ == "__main__":
    main()
