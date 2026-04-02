# Como funcionam os testes com `pytest`

Este projeto utiliza a biblioteca **pytest** para testar automaticamente o programa `exemplo_de_solucao.py`, que calcula a quantidade de cédulas para um determinado valor.

A seguir, uma explicação simples para quem nunca utilizou testes automatizados.

## O que é o `pytest`?

O `pytest` é uma ferramenta que verifica automaticamente se seu código está funcionando corretamente.  
Em vez de testar manualmente (digitando valores toda vez), você escreve testes que fazem isso por você.

## Estrutura esperada

O projeto deve ter pelo menos estes arquivos:

- `exemplo_de_solucao.py`: programa principal (com `input()` e `print()`).
- `test_troco.py`: arquivo com os testes.

## Como os testes funcionam neste projeto

Como o programa não possui funções (ele roda direto com `input()`), o teste precisa:

1. **Simular a entrada do usuário**  
   Em vez de digitar manualmente, o teste fornece um valor automaticamente.
2. **Executar o arquivo Python**  
   O `pytest` roda o arquivo `exemplo_de_solucao.py` como se fosse o usuário executando.
3. **Capturar o que foi impresso na tela**  
   Tudo que o programa imprime (`print`) é armazenado.
4. **Comparar com o resultado esperado**  
   O teste verifica se a saída do programa está exatamente igual ao esperado.

## Ferramentas utilizadas no teste

- **`monkeypatch`**: simula o `input()`, fornecendo valores automaticamente.
- **`capsys`**: captura o que foi exibido no terminal (`print`).
- **`runpy.run_path()`**: executa o arquivo `exemplo_de_solucao.py` dentro do teste.

## Como executar os testes

1. Instale o `pytest` (caso ainda não tenha):

```bash
pip install pytest
```

2. No terminal, dentro da pasta do projeto, execute:

```bash
pytest
```

## Resultado esperado

Se tudo estiver correto, você verá algo como:

```txt
6 passed in 0.07s
```

Isso significa que todos os testes foram aprovados.

Se houver erro, o `pytest` mostrará:

- qual teste falhou;
- qual foi a saída esperada;
- qual foi a saída real.

## Observações importantes

- O teste depende **exatamente** do texto impresso.  
  Qualquer diferença (espaço, acento, quebra de linha) pode causar falha.
- Evite mensagens extras no `input()`, como:

```python
input("Digite um valor: ")
```

Isso pode interferir no teste.
Ou seja, caso detecte isso, altere para:

```python
input()
```

## Conclusão

Os testes com `pytest` ajudam a garantir que seu programa está correto de forma rápida e automática.  
Mesmo em códigos simples e sequenciais, como este, já é possível aplicar testes e melhorar a confiabilidade da solução.
Sempre confira se a saída do programa está exatamente igual ao esperado para evitar falhas nos testes.
