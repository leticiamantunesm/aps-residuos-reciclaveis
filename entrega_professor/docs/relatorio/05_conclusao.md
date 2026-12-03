# 5 CONCLUSÃO

**Identificação**  
Integrante: Letícia Mateus Antunes de Melo  
Orientador: Mario Quinello  

---

O presente trabalho propôs e desenvolveu, no âmbito das Atividades Práticas Supervisionadas da UNIP, uma aplicação de Processamento Digital de Imagens e Visão Computacional para **segmentação e classificação de resíduos sólidos recicláveis** (garrafa PET, lata de alumínio e papelão), alinhada ao tema de sustentabilidade ambiental.

Em relação aos objetivos específicos, considera-se que:

a) o referencial teórico fundamentou aquisição, filtragem (Gaussiano e mediana), segmentação (Otsu, adaptativa e distância ao fundo), morfologia com preenchimento de buracos, descritores geométricos e de cor (HSV), além de uma proposta de VC em duas camadas;  
b) os filtros foram implementados de forma modular e comparáveis na interface;  
c) a segmentação default `bg_distance`, associada à morfologia com *fill*, produziu máscaras utilizáveis inclusive em latas metálicas com reflexos — caso em que Otsu puro falhava;  
d) o classificador por regras (geometria + HSV) distinguiu as três classes de modo interpretável;  
e) a Streamlit e os mosaicos Matplotlib viabilizam demonstração e figuras “antes/depois”;  
f) a metodologia de testes (pytest, avaliação em lote, amostra real) documentou desempenho e limitações.

No conjunto **sintético** de 36 imagens, a configuração default (Gaussiano + `bg_distance`) alcançou **acurácia de 97,22%**. Na **amostra real** de três fotografias (PET, lata, papelão), todas foram classificadas corretamente após a correção do *pipeline*. Esses resultados validam a prova de conceito acadêmica, sem esgotar cenários industriais com fundo cluttered ou múltiplos objetos.

Do ponto de vista socioambiental, o projeto ilustra como PDI em *software* livre pode apoiar a preparação de dados para automação parcial da coleta seletiva. A contribuição imediata é educacional e metodológica: fluxo completo, documentado e demonstrável.

**Limitações:** dependência de fundo relativamente homogêneo; sensibilidade a pose e a objetos com cor atípica; amostra real ainda reduzida. **Trabalhos futuros:** ampliar o *dataset* real; baseline k-NN/SVM sobre o vetor \(\mathbf{x}\); eventual CNN sobre recortes mascarados.

Em síntese, o APS cumpriu o ciclo pesquisa–implementação–avaliação previsto no manual da disciplina, com sistema funcional alinhado ao relatório e caminho claro de evolução tecnológica a serviço da sustentabilidade ambiental.
