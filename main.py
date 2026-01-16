# -*- coding: utf-8 -*-
"""
Main: Execução Principal do Projeto
Estatística Aplicada a Detectores de Partículas Subatômicas
Autor: Luiz Tiago Wilcke, Estudante de Estatística - Unisociesc
"""

import os
import sys
import numpy as np
import matplotlib.pyplot as plt

# Adicionar diretório de módulos ao path
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

def criar_diretorio_graficos():
    """Cria diretório para gráficos se não existir"""
    if not os.path.exists('graficos'):
        os.makedirs('graficos')
    if not os.path.exists('resultados'):
        os.makedirs('resultados')

def executar_modulos_distribuicoes():
    """Executa módulos de distribuições"""
    print("\n" + "="*70)
    print("GRUPO 1: DISTRIBUIÇÕES ESTATÍSTICAS")
    print("="*70)
    
    from modulos.distribuicoes import distribuicao_poisson
    from modulos.distribuicoes import distribuicao_gaussiana
    from modulos.distribuicoes import distribuicao_landau
    from modulos.distribuicoes import distribuicao_exponencial
    from modulos.distribuicoes import distribuicao_binomial
    from modulos.distribuicoes import distribuicao_chi_quadrado
    from modulos.distribuicoes import distribuicao_breit_wigner
    from modulos.distribuicoes import distribuicao_maxwell_boltzmann
    from modulos.distribuicoes import distribuicao_fermi_dirac
    from modulos.distribuicoes import distribuicao_bose_einstein
    
    distribuicao_poisson.executar_exemplo()
    distribuicao_gaussiana.executar_exemplo()
    distribuicao_landau.executar_exemplo()
    distribuicao_exponencial.executar_exemplo()
    distribuicao_binomial.executar_exemplo()
    distribuicao_chi_quadrado.executar_exemplo()
    distribuicao_breit_wigner.executar_exemplo()
    distribuicao_maxwell_boltzmann.executar_exemplo()
    distribuicao_fermi_dirac.executar_exemplo()
    distribuicao_bose_einstein.executar_exemplo()

def executar_modulos_sinais():
    """Executa módulos de análise de sinais"""
    print("\n" + "="*70)
    print("GRUPO 2: ANÁLISE DE SINAIS")
    print("="*70)
    
    from modulos.analise_sinais import ruido_detector
    from modulos.analise_sinais import razao_sinal_ruido
    from modulos.analise_sinais import filtro_passa_baixa
    from modulos.analise_sinais import transformada_fourier
    from modulos.analise_sinais import convolucao_resposta
    from modulos.analise_sinais import correlacao_temporal
    from modulos.analise_sinais import analise_pulso
    from modulos.analise_sinais import tempo_morto
    from modulos.analise_sinais import pile_up
    
    ruido_detector.executar_exemplo()
    razao_sinal_ruido.executar_exemplo()
    filtro_passa_baixa.executar_exemplo()
    transformada_fourier.executar_exemplo()
    convolucao_resposta.executar_exemplo()
    correlacao_temporal.executar_exemplo()
    analise_pulso.executar_exemplo()
    tempo_morto.executar_exemplo()
    pile_up.executar_exemplo()

def executar_modulos_reconstrucao():
    """Executa módulos de reconstrução"""
    print("\n" + "="*70)
    print("GRUPO 3: RECONSTRUÇÃO DE EVENTOS")
    print("="*70)
    
    from modulos.reconstrucao import reconstrucao_vertice
    from modulos.reconstrucao import reconstrucao_trajetoria
    from modulos.reconstrucao import ajuste_minimos_quadrados
    from modulos.reconstrucao import filtro_kalman
    from modulos.reconstrucao import identificacao_particula
    from modulos.reconstrucao import calorimetria
    from modulos.reconstrucao import espectrometria_massa
    from modulos.reconstrucao import momento_particula
    from modulos.reconstrucao import secao_choque
    from modulos.reconstrucao import luminosidade
    
    reconstrucao_vertice.executar_exemplo()
    reconstrucao_trajetoria.executar_exemplo()
    ajuste_minimos_quadrados.executar_exemplo()
    filtro_kalman.executar_exemplo()
    identificacao_particula.executar_exemplo()
    calorimetria.executar_exemplo()
    espectrometria_massa.executar_exemplo()
    momento_particula.executar_exemplo()
    secao_choque.executar_exemplo()
    luminosidade.executar_exemplo()

def executar_modulos_calibracao():
    """Executa módulos de calibração"""
    print("\n" + "="*70)
    print("GRUPO 4: CALIBRAÇÃO E EFICIÊNCIA")
    print("="*70)
    
    from modulos.calibracao import calibracao_energia
    from modulos.calibracao import calibracao_tempo
    from modulos.calibracao import eficiencia_geometrica
    from modulos.calibracao import eficiencia_deteccao
    from modulos.calibracao import aceitacao_detector
    from modulos.calibracao import correcao_sistematica
    from modulos.calibracao import incerteza_medicao
    from modulos.calibracao import matriz_resposta
    from modulos.calibracao import unfolding
    from modulos.calibracao import bootstrap_detector
    
    calibracao_energia.executar_exemplo()
    calibracao_tempo.executar_exemplo()
    eficiencia_geometrica.executar_exemplo()
    eficiencia_deteccao.executar_exemplo()
    aceitacao_detector.executar_exemplo()
    correcao_sistematica.executar_exemplo()
    incerteza_medicao.executar_exemplo()
    matriz_resposta.executar_exemplo()
    unfolding.executar_exemplo()
    bootstrap_detector.executar_exemplo()

def executar_modulos_avancado():
    """Executa módulos avançados"""
    print("\n" + "="*70)
    print("GRUPO 5: ANÁLISE AVANÇADA")
    print("="*70)
    
    from modulos.avancado import teste_hipotese
    from modulos.avancado import limite_confianca
    from modulos.avancado import descoberta_particula
    from modulos.avancado import analise_bayesiana
    from modulos.avancado import monte_carlo_detector
    from modulos.avancado import redes_neurais_detector
    from modulos.avancado import analise_multivariada
    from modulos.avancado import correlacao_angular
    from modulos.avancado import espectro_raios_cosmicos
    from modulos.avancado import fluxo_particulas
    
    teste_hipotese.executar_exemplo()
    limite_confianca.executar_exemplo()
    descoberta_particula.executar_exemplo()
    analise_bayesiana.executar_exemplo()
    monte_carlo_detector.executar_exemplo()
    redes_neurais_detector.executar_exemplo()
    analise_multivariada.executar_exemplo()
    correlacao_angular.executar_exemplo()
    espectro_raios_cosmicos.executar_exemplo()
    fluxo_particulas.executar_exemplo()

def gerar_graficos():
    """Gera todos os gráficos do projeto"""
    print("\n" + "="*70)
    print("GERANDO GRÁFICOS")
    print("="*70)
    
    from modulos.distribuicoes import distribuicao_poisson
    from modulos.distribuicoes import distribuicao_gaussiana
    from modulos.distribuicoes import distribuicao_landau
    from modulos.distribuicoes import distribuicao_exponencial
    from modulos.distribuicoes import distribuicao_binomial
    from modulos.distribuicoes import distribuicao_chi_quadrado
    from modulos.distribuicoes import distribuicao_breit_wigner
    from modulos.distribuicoes import distribuicao_maxwell_boltzmann
    from modulos.distribuicoes import distribuicao_fermi_dirac
    from modulos.distribuicoes import distribuicao_bose_einstein
    from modulos.analise_sinais import razao_sinal_ruido
    from modulos.analise_sinais import filtro_passa_baixa
    from modulos.analise_sinais import transformada_fourier
    from modulos.analise_sinais import tempo_morto
    from modulos.analise_sinais import pile_up
    from modulos.reconstrucao import filtro_kalman
    from modulos.reconstrucao import identificacao_particula
    from modulos.reconstrucao import calorimetria
    from modulos.reconstrucao import espectrometria_massa
    from modulos.reconstrucao import momento_particula
    from modulos.calibracao import eficiencia_geometrica
    from modulos.calibracao import matriz_resposta
    from modulos.avancado import limite_confianca
    from modulos.avancado import analise_bayesiana
    from modulos.avancado import correlacao_angular
    from modulos.avancado import espectro_raios_cosmicos
    
    # Gráficos
    distribuicao_poisson.plotar_distribuicao(5.0, salvar="graficos/01_poisson.png")
    distribuicao_poisson.plotar_comparacao_multiplas_medias([1,3,5,10,20], salvar="graficos/02_poisson_comp.png")
    distribuicao_gaussiana.plotar_gaussiana(100, 5, salvar="graficos/03_gaussiana.png")
    distribuicao_landau.plotar_landau(salvar="graficos/04_landau.png")
    distribuicao_landau.plotar_bethe_bloch(salvar="graficos/05_bethe_bloch.png")
    distribuicao_exponencial.plotar_decaimento(2.2, salvar="graficos/06_decaimento.png")
    distribuicao_binomial.plotar_binomial(100, 0.85, salvar="graficos/07_binomial.png")
    distribuicao_chi_quadrado.plotar_chi2([1,2,5,10], salvar="graficos/08_chi2.png")
    distribuicao_breit_wigner.plotar_breit_wigner(91.2, 2.5, "Z boson", salvar="graficos/09_breit_wigner.png")
    distribuicao_maxwell_boltzmann.plotar_maxwell_boltzmann(300, 4.65e-26, "N2", salvar="graficos/10_maxwell.png")
    distribuicao_fermi_dirac.plotar_fermi_dirac(5.0, [0, 300, 1000], salvar="graficos/11_fermi_dirac.png")
    distribuicao_bose_einstein.plotar_bose_einstein(5778, salvar="graficos/12_planck.png")
    razao_sinal_ruido.plotar_snr_vs_tempo(10, 100, 500, salvar="graficos/13_snr.png")
    filtro_passa_baixa.plotar_resposta_frequencia(1000, 10000, [1,2,4], salvar="graficos/14_filtro.png")
    tempo_morto.plotar_tempo_morto(1e-6, salvar="graficos/15_deadtime.png")
    pile_up.plotar_pileup_vs_taxa(1e-6, salvar="graficos/16_pileup.png")
    
    np.random.seed(42)
    pos = np.linspace(0, 100, 50)
    med = pos + np.random.normal(0, 5, 50)
    estados = filtro_kalman.filtro_kalman_1d_posicao_velocidade(med, 5, 0.1)
    filtro_kalman.plotar_kalman(med, estados, pos, salvar="graficos/17_kalman.png")
    
    identificacao_particula.plotar_dedx_vs_p([0.000511, 0.1057, 0.1396, 0.4937, 0.9383],
                                              ['e', 'μ', 'π', 'K', 'p'], salvar="graficos/18_pid.png")
    calorimetria.plotar_perfil_chuveiro(100, 1.76, salvar="graficos/19_shower.png")
    
    massas = np.random.normal(91.2, 2.5, 1000)
    espectrometria_massa.plotar_espectro_massa(massas, "Z boson", 91.2, salvar="graficos/20_massa_inv.png")
    
    print("   20 gráficos gerados em 'graficos/'")

def main():
    """Função principal"""
    print("="*70)
    print("ESTATÍSTICA APLICADA A DETECTORES DE PARTÍCULAS SUBATÔMICAS")
    print("Autor: Luiz Tiago Wilcke, Estudante de Estatística - Unisociesc")
    print("="*70)
    
    criar_diretorio_graficos()
    
    # Criar arquivos __init__.py
    for pasta in ['modulos', 'modulos/distribuicoes', 'modulos/analise_sinais',
                  'modulos/reconstrucao', 'modulos/calibracao', 'modulos/avancado']:
        init_file = os.path.join(pasta, '__init__.py')
        if not os.path.exists(init_file):
            with open(init_file, 'w') as f:
                f.write('# -*- coding: utf-8 -*-\n')
    
    executar_modulos_distribuicoes()
    executar_modulos_sinais()
    executar_modulos_reconstrucao()
    executar_modulos_calibracao()
    executar_modulos_avancado()
    gerar_graficos()
    
    print("\n" + "="*70)
    print("EXECUÇÃO COMPLETA!")
    print("="*70)
    print(f"Total de módulos executados: 50")
    print(f"Gráficos gerados: 20")
    print("="*70)

if __name__ == "__main__":
    main()
