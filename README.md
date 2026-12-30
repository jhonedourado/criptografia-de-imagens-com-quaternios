# Uma Introdução aos Quatérnios por Meio da Criptografia de Imagens Coloridas

Olá! Este repositório reúne os códigos que escrevi para o meu Trabalho de Conclusão de Curso do Bacharelado em Ciências Exatas e Tecnológicas da Universidade Federal do Recôncavo da Bahia (UFRB).

A ideia aqui foi explorar a teoria dos quatérnions na prática usando criptografia de imagens coloridas (RGB) como fio condutor. Na implementação, combinei duas camadas de difusão aditiva modular ($\bmod\,256$) com rotação tridimensional por quatérnions unitários, além de montar scripts para calcular métricas e comparar histogramas.

## Como o Esquema Funciona

1. **Chave (`chave.py`):** gera um quatérnio aleatório $[w, x, y, z]$ e o normaliza para ficar na esfera unitária $S^3 \subset \mathbb{R}^4$. Também inclui uma função para alterar levemente a chave e testar a sensibilidade.
2. **Operações (`operacoes.py`):** reúne a multiplicação de quatérnios, o conjugado e a rotação $q\,v\,\bar{q}$ aplicada a quatérnios puros $[0, R, G, B]$.
3. **Criptografia (`criptografia.py`):** aplica uma difusão modular direta, outra reversa e, em seguida, rotaciona cada pixel como um quatérnio puro.
4. **Descriptografia (`descriptografia.py`):** desfaz a rotação e inverte as duas etapas de difusão modular na ordem contrária.

## Estrutura do Repositório

* `main.py`: executa o fluxo principal, salva as imagens geradas, imprime as métricas no terminal e exibe os histogramas.
* `chave.py`: cria o quatérnio inicial, normaliza a chave e gera uma chave perturbada.
* `operacoes.py`: implementa a álgebra básica dos quatérnions e a rotação em $\mathbb{R}^3$.
* `criptografia.py`: aplica as difusões modulares e a rotação por quatérnio.
* `descriptografia.py`: reverte o processo de cifragem.
* `alteracao_pixel.py`: altera um pixel da imagem original para testar a sensibilidade à entrada.
* `npcr_uaci.py`: calcula `NPCR` e `UACI` (com amplitude dinâmica `L`) entre duas imagens.
* `teste_qui_quadrado.py`: calcula o teste $\chi^2$ por canal em relação à frequência uniforme esperada.
* `encryption_quality.py`: calcula o `EQ` por canal, a média RGB e o `EQ_max` teórico.
* `histograma.py`: plota os histogramas comparativos entre a imagem original e a criptografada.

## Requisitos e Instalação

Você vai precisar de **Python 3.x** e das seguintes bibliotecas:

* `numpy`
* `Pillow` (`PIL`)
* `opencv-python` (`cv2`)
* `matplotlib`

### Passo a passo para preparar o ambiente

1. Clone ou baixe este repositório:
   ```bash
   git clone https://github.com/SEU-USUARIO/SEU-REPOSITORIO.git
   cd SEU-REPOSITORIO
   ```

2. (Opcional, mas recomendado) Crie e ative um ambiente virtual:
   ```bash
   python -m venv venv
   # No Windows:
   venv\Scripts\activate
   # No Linux/macOS:
   source venv/bin/activate
   ```

3. Instale as dependências:
   ```bash
   pip install numpy pillow opencv-python matplotlib
   ```

## Como Rodar

> **Vale conferir antes de executar:** no `main.py` há um `import` de `calc_psnr` vindo de um módulo `psnr`. Certifique-se de que o arquivo `psnr.py` esteja na mesma pasta dos demais scripts para evitar erro de importação.

1. Coloque a imagem que deseja testar na raiz do projeto (no `main.py`, o nome padrão é `foto-ufrb.jpg`, mas você pode trocar alterando a variável `nome_img` e a extensão no arquivo).
2. Execute o fluxo principal:
   ```bash
   python main.py
   ```
3. Ao rodar o `main.py`, o código vai:
   * Gerar a chave quaterniônica e cifrar a imagem;
   * Salvar as imagens `*-criptografada.png`, `*-descriptografada.png`, `*-alterada.png`, `*-alterada-criptografada.png` e `*-descriptografada-com-chave-alterada.png`;
   * Imprimir no terminal os valores do quatérnio, chave, chave alterada, `PSNR`, `NPCR`, `UACI` e $\chi^2$ (original e criptografada, no padrão BGR do OpenCV);
   * Exibir os gráficos comparativos de histograma para cada canal de cor.

### Calculando a Eficiência de Qualidade (`EQ`)

O script `encryption_quality.py` roda de forma independente e já está configurado com `foto-ufrb.jpg` e `foto-ufrb-criptografada.png`. Se quiser testar outra imagem, basta atualizar esses caminhos no final do arquivo e executar:

```bash
python encryption_quality.py
```

Ele vai imprimir no terminal o `EQ` de cada canal (`R`, `G`, `B`), a média RGB e o valor teórico de `EQ_max` para as dimensões da imagem.

## Uma Nota sobre o Escopo e a Segurança

Esse código foi feito com foco **acadêmico e experimental** para o TCC, buscando entender e visualizar como os quatérnions se comportam na cifragem de imagens. Como também discuto no trabalho, a linearidade da rotação aliada às etapas de difusão sem dependência de chave faz com que o esquema tenha vulnerabilidades frente a ataques de texto claro conhecido caso os valores reais não normalizados sejam expostos.

## Autor

Feito por **Jhone Dourado**, no âmbito do TCC do Bacharelado em Ciências Exatas e Tecnológicas da Universidade Federal do Recôncavo da Bahia (UFRB).

## Licença

Ainda estou definindo qual licença usar aqui no repositório (provavelmente algo simples como a [MIT License](https://opensource.org/licenses/MIT) para deixar aberto para consulta e reuso acadêmico).
