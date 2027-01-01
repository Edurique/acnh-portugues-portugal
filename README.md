# Animal Crossing: New Horizons em português de Portugal 🇵🇹

Tradução não oficial, feita por fãs, para a **versão 3.0.3** do jogo na Nintendo Switch com Atmosphère.

- **Tratamento por tu** em todos os diálogos, como nos outros jogos da série em português
- Vocabulário e expressões de Portugal, com trocadilhos e piadas adaptados
- Nomes dos habitantes e as suas expressões reescritos (Bitoque, Salpicão, Farrusco…)
- Logótipo e letreiros em português (Loja Nook, Cafetaria…)
- Funciona com a consola em inglês, em jogos europeus e americanos

## O que precisas

1. Uma Switch com Atmosphère e a tua própria cópia do jogo, atualizada para a 3.0.3
2. O mod de tradução brasileira **ACNH 2.5.3**, do canal [eu sou o depois](https://www.youtube.com/watch?v=62LapaRe9S4)
3. [Python 3](https://www.python.org/downloads/) no computador

Este repositório **não contém ficheiros do jogo nem o mod original**. Só traz as alterações, que são aplicadas por cima do mod 2.5.3.

## Instalação

1. Descarrega este repositório (**Code → Download ZIP**) e extrai-o.
2. Extrai também o mod ACNH 2.5.3, sem alterar nada.
3. Abre um terminal na pasta deste repositório e corre:

   ```
   pip install zstandard
   python aplicar.py "caminho/para/ACNH 2.5.3"
   ```

4. No cartão SD, apaga a pasta `atmosphere/contents/01006F8002326000`, se existir. A tua gravação não está aí.
5. Copia a pasta `saida/atmosphere` para a raiz do cartão SD.
6. Põe a consola em inglês e abre o jogo.

Para desinstalar, apaga a pasta `atmosphere/contents/01006F8002326000`.

## Encontraste um erro?

Abre uma [issue](../../issues) com uma foto do ecrã ou a frase, e diz como a dirias em Portugal. Todas as sugestões são bem-vindas.

## Créditos

- Base: mod de tradução brasileira ACNH 2.5.3, divulgado pelo canal [eu sou o depois](https://www.youtube.com/watch?v=62LapaRe9S4)
- Adaptação para português de Portugal: [Edurique](https://github.com/Edurique)

Animal Crossing é uma marca da Nintendo. Este projeto não tem qualquer ligação à Nintendo, é gratuito e não pode ser vendido.
