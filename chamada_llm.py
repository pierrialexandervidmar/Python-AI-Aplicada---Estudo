import openai  # Adicionado para os blocos 'except' funcionarem
import json
from openai import OpenAI
import textwrap

client_openai = OpenAI(
    base_url="http://127.0.0.1:1234/v1",
    api_key="lm-studio-api-key",
    timeout=240,
)

def analisar_resenha(linha_de_texto):
    # textwrap.dedent remove os espaços em branco extras da indentação do código
    system_instruction = textwrap.dedent("""\
        Você é um especialista em análise de dados e conversão de dados para JSON.
        Você receberá uma linha de texto que é uma resenha de um aplicativo em um marktplace online.
        Eu quero que você analise essa resenha, e me retorne um JSON com as seguintes chaves:
        - 'usuario': o nome do usuário que fez a resenha
        - 'resenha_original': a resenha no idioma original que você recebeu
        - 'resenha_pt': a resenha traduzida para o português
        - 'avaliacao': uma avalicao se essa resenha foi 'Positiva', 'Negativa' ou 'Neutra' (apenas uma dessas opções)

        Exemplo de entrada:
        '879485937$Pedro Silva$This is a positive review for the app'

        Exemplo de saída:
        {
            "usuario": "Pedro Silva",
            "resenha_original": "This is a positive review for the app",
            "resenha_pt": "Esta é uma resenha positiva para o aplicativo",
            "avaliacao": "Positiva"
        }

        Regra importante: você deve retornar apenas o JSON, sem nenhum outro texto além do JSON.\
    """)

    user_query = f"Resenha: {linha_de_texto}"

    try:
        response_llm = client_openai.chat.completions.create(
            model="google/gemma-4-e4b",
            messages=[
                {
                    "role": "system", 
                    "content": system_instruction
                },
                {
                    "role": "user", 
                    "content": user_query
                }
            ],
            stream=True,
            temperature=0.2,
            # response_format={"type": "json_object"},
        )
        
        print("Análise técnica iniciada:\n" + "-"*30)

        # Concatenando o conteúdo da resposta
        resposta_completa = ""

        for chunk in response_llm:
            conteudo_bruto = chunk.choices[0].delta.content
            if conteudo_bruto:
                texto_limpo = conteudo_bruto.replace("```json", "").replace("```", "")
                print(texto_limpo, end="", flush=True)
                resposta_completa += texto_limpo

        print("\n" + "-"*30)

        # --- LIMPEZA DO MARKDOWN (Garantia anti-erro) ---
        resposta_limpa = resposta_completa.strip()
        if resposta_limpa.startswith("```"):
            # Divide por linhas e remove qualquer linha que contenha as crases do markdown
            linhas = resposta_limpa.splitlines()
            linhas_filtradas = [l for l in linhas if not l.strip().startswith("```")]
            resposta_limpa = "\n".join(linhas_filtradas).strip()
        
        # Agora o texto vai chegar para o json.loads começando estritamente com {
        return json.loads(resposta_limpa)

    except openai.APIConnectionError:
        print("\nErro: Não foi possível conectar ao servidor local do LM Studio. Verifique se ele está ativo.")
    except openai.RateLimitError:
        print("\nErro: O servidor local está sobrecarregado.")
    except Exception as e:
        print(f"\nOcorreu um erro inesperado: {e}")

# --- EXEMPLO DE EXECUÇÃO ---
if __name__ == "__main__":
    exemplo_linha = "99882233$John Doe$I hated the new update, it keeps crashing all the time!"
    analisar_resenha(exemplo_linha)