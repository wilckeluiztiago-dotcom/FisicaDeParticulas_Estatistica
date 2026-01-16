# Estatística Aplicada a Detectores de Partículas Subatômicas

**Autor:** Luiz Tiago Wilcke, Estudante de Estatística - Unisociesc

## Descrição

Este projeto implementa um conjunto completo de **50 módulos Python** para análise estatística aplicada a detectores de partículas subatômicas, como aqueles usados em aceleradores de partículas (CERN, Fermilab) e experimentos de raios cósmicos (Pierre Auger, IceCube).

## Estrutura do Projeto

```
DetectorEstatistica/
├── main.py                    # Script principal
├── README.md                  # Este arquivo
├── artigo/
│   └── artigo_detector_estatistica.tex   # Artigo LaTeX (50 páginas)
├── graficos/                  # 20+ gráficos gerados
├── resultados/                # Resultados numéricos
└── modulos/
    ├── distribuicoes/         # Módulos 1-10
    ├── analise_sinais/        # Módulos 11-20
    ├── reconstrucao/          # Módulos 21-30
    ├── calibracao/            # Módulos 31-40
    └── avancado/              # Módulos 41-50
```

## Módulos Implementados

### Grupo 1: Distribuições Estatísticas (1-10)
1. **Poisson** - Contagem de partículas
2. **Gaussiana** - Resolução de detectores
3. **Landau** - Perda de energia (Bethe-Bloch)
4. **Exponencial** - Decaimento de partículas
5. **Binomial** - Eficiência de detecção
6. **Chi-Quadrado** - Testes de hipóteses
7. **Breit-Wigner** - Ressonâncias
8. **Maxwell-Boltzmann** - Velocidades térmicas
9. **Fermi-Dirac** - Férmions
10. **Bose-Einstein** - Bósons

### Grupo 2: Análise de Sinais (11-20)
11. Ruído em detectores
12. Razão sinal-ruído (SNR)
13. Filtro passa-baixa
14. Transformada de Fourier
15. Convolução e resposta
16. Deconvolução
17. Correlação temporal
18. Análise de pulso
19. Dead time
20. Pile-up

### Grupo 3: Reconstrução de Eventos (21-30)
21. Reconstrução de vértice
22. Reconstrução de trajetória
23. Mínimos quadrados
24. Filtro de Kalman
25. Identificação de partículas
26. Calorimetria
27. Massa invariante
28. Momento de partícula
29. Seção de choque
30. Luminosidade

### Grupo 4: Calibração e Eficiência (31-40)
31. Calibração energética
32. Calibração temporal
33. Eficiência geométrica
34. Eficiência de detecção
35. Aceitação do detector
36. Correção sistemática
37. Incerteza de medição
38. Matriz de resposta
39. Unfolding estatístico
40. Análise bootstrap

### Grupo 5: Análise Avançada (41-50)
41. Teste de hipóteses
42. Limites de confiança
43. Descoberta de partículas (5σ)
44. Análise Bayesiana
45. Monte Carlo
46. Machine Learning
47. Análise multivariada (PCA)
48. Correlação angular
49. Espectro de raios cósmicos
50. Fluxo de partículas

## Equações Principais

### Distribuição de Poisson
$$P(n; \mu) = \frac{\mu^n e^{-\mu}}{n!}$$

### Distribuição Gaussiana
$$f(x) = \frac{1}{\sigma\sqrt{2\pi}} \exp\left(-\frac{(x-\mu)^2}{2\sigma^2}\right)$$

### Fórmula de Bethe-Bloch
$$-\frac{dE}{dx} = Kz^2 \frac{Z}{A} \frac{1}{\beta^2} \left[\ln\frac{2m_ec^2\beta^2\gamma^2}{I} - \beta^2\right]$$

### Seção de Choque
$$\sigma = \frac{N}{\mathcal{L} \cdot \varepsilon}$$

### Significância de Descoberta
$$Z = \sqrt{2\left[(s+b)\ln\left(1+\frac{s}{b}\right) - s\right]}$$

## Requisitos

```bash
pip install numpy scipy matplotlib
```

## Execução

```bash
python main.py
```

## Resultados

O script gera:
- **20 gráficos** em `graficos/`
- **Resultados numéricos** com 5 dígitos de precisão
- **Artigo LaTeX** de 50 páginas em `artigo/`

## Licença

Este projeto é de uso acadêmico.

---
*Desenvolvido para estudos de Estatística aplicada à Física de Partículas*
