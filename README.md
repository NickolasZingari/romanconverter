# Roman to Integer (LeetCode #13)

Solução em Python para o problema **13. Roman to Integer** do [LeetCode](https://leetcode.com/problems/roman-to-integer/).

## Sobre o problema

Dado um numeral romano representado como string `s`, convertê-lo para um número inteiro.

Os símbolos romanos e seus respectivos valores são:

| Símbolo | Valor |
| :---: | :---: |
| `I` | 1 |
| `V` | 5 |
| `X` | 10 |
| `L` | 50 |
| `C` | 100 |
| `D` | 500 |
| `M` | 1000 |

Quando um símbolo de menor valor aparece antes de um símbolo de maior valor, ele é subtraído em vez de somado (por exemplo, `IV = 4`, `IX = 9`, `CM = 900`).

## Abordagem

A classe `Solution` em [`romanconverter.py`](romanconverter.py) percorre a string da esquerda para a direita:

1. Normaliza a entrada para minúsculas (`s.lower()`).
2. Compara o valor do caractere atual com o próximo:
   - Se for menor que o próximo, soma a diferença (`proximo - atual`) e avança 2 posições.
   - Caso contrário, soma o valor atual e avança 1 posição.

### Complexidade

- **Tempo:** `O(n)`, onde `n` é o comprimento da string.
- **Espaço:** `O(1)` auxiliar (o dicionário de símbolos tem tamanho fixo; `s.lower()` cria uma cópia da entrada de tamanho `n`).

## Como usar

```python
from romanconverter import Solution

sol = Solution()
print(sol.romanToInt("III"))      # 3
print(sol.romanToInt("LVIII"))    # 58
print(sol.romanToInt("MCMXCIV"))  # 1994
```

## Testes

O repositório inclui testes unitários usando `unittest` da biblioteca padrão do Python (sem dependências externas). Para executar:

```bash
python -m unittest discover -v
```

## Licença

Este projeto está licenciado sob a licença MIT — veja o arquivo [LICENSE](LICENSE) para mais detalhes.
