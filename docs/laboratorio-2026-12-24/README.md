# Laboratório de 24/Dez/2026 (rodada 4)

Material do laboratório, não é código do motor. Nenhum vídeo, ponto de corpo ou rótulo do conjunto de dados está aqui:
a licença dele é só para pesquisa. Aqui ficam os programas e os números somados.

| Arquivo | O que é |
|---|---|
| `extrai.py` | Lê vídeos com o leitor de corpo (MediaPipe 1.5.0, modelo leve) e grava só os pontos, em `.npz`. Gira a imagem 90°, porque os vídeos usados estão deitados. |
| `mov2.py` | Os detectores de movimento (pulo, agachar, polichinelo, braços para cima, joelho alto, energia). Só olham o passado, como num jogo ao vivo. |
| `mov.py` | Leitura dos trechos rotulados (função `trechos`) e a primeira tentativa dos detectores, guardada para comparação. |
| `final.py` | A avaliação: sessões separadas, 30, 15 e 10 leituras por segundo, contagem e energia. |
| `resultado.txt` | A saída do `final.py` (antes do último ajuste do polichinelo, descrito na rodada 4). |
| `proposta-sala-sem-biblioteca.js` | A função que conserta as salas dos jogos na TV de 2021. É uma proposta para o repositório `kids`. |

Para repetir: baixar o conjunto QEVD-FIT-COACH (Hugging Face, `Voxel51/qualcomm-exercise-video-dataset-benchmark`), pôr os
vídeos em `data/`, o `samples.json` ao lado, e rodar `extrai.py <modelo> kp2 data/*.mp4` e depois `final.py`.
