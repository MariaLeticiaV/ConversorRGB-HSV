# Projeto de Computação Gráfica
## Conversão RGB para HSV com OpenCV

### Objetivo
Desenvolver uma aplicação capaz de:

- carregar uma imagem RGB;
- converter a imagem para HSV;
- visualizar a imagem original e convertida;
- exibir valores HSV de pixels da imagem.

---

# Tecnologias utilizadas

- Python
- OpenCV
- Tkinter
- Pillow
- NumPy

---

# Como executar

## 1. Criar ambiente virtual

```bash
python -m venv venv
```

## 2. Ativar ambiente virtual

### Windows

```bash
venv\Scripts\activate
```

### Linux/Mac

```bash
source venv/bin/activate
```

---

## 3. Instalar dependências

```bash
pip install -r requirements.txt
```

---

## 4. Executar projeto

```bash
python main.py
```

---

# Funcionamento

O usuário pode:

1. abrir uma imagem;
2. visualizar a imagem original;
3. converter a imagem para HSV;
4. visualizar a imagem convertida;
5. visualizar os valores HSV do pixel central.

---

# Explicação RGB → HSV

O modelo RGB representa cores utilizando:

- Red (Vermelho)
- Green (Verde)
- Blue (Azul)

Já o modelo HSV representa:

- Hue (Matiz)
- Saturation (Saturação)
- Value (Brilho)

A conversão RGB → HSV facilita tarefas de:

- segmentação de cores;
- visão computacional;
- processamento de imagens.

---

# Explicação dos parâmetros 0, 2 e 4 no Hue

O cálculo do Hue depende da componente dominante da cor RGB.

As fórmulas utilizadas são:

## Quando R é o maior valor

```text
H = 60 × ((G - B)/Δ + 0)
```

## Quando G é o maior valor

```text
H = 60 × ((B - R)/Δ + 2)
```

## Quando B é o maior valor

```text
H = 60 × ((R - G)/Δ + 4)
```

Onde:

```text
Δ = valor máximo - valor mínimo
```

Os valores:

- 0
- 2
- 4

são deslocamentos utilizados para posicionar corretamente a cor no círculo cromático.

Eles representam:

| Valor | Região da Cor |
|---|---|
| 0 | Vermelho |
| 2 | Verde |
| 4 | Azul |

Como cada setor possui 60 graus:

```text
0 × 60 = 0°
2 × 60 = 120°
4 × 60 = 240°
```

Assim, o algoritmo consegue identificar corretamente a tonalidade da cor.

---

# Resultado

O sistema apresenta:

- imagem original;
- imagem convertida para HSV;
- valores HSV do pixel central.

---

# Referência

https://embarcados.com.br/processamento-de-imagens-com-opencv-no-raspberry-pi-zero/