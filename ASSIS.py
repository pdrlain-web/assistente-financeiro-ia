"""
🏦 ASSISTENTE FINANCEIRO INTELIGENTE
Experiência digital de relacionamento financeiro com IA Generativa
"""

import json
import os
from datetime import datetime

# ============================================
# BASE DE CONHECIMENTO - FAQ FINANCEIRO
# ============================================

FAQ_FINANCEIRO = {
    "o que é pix": "O PIX é um sistema de pagamentos instantâneos criado pelo Banco Central do Brasil. Funciona 24h por dia, 7 dias por semana, e permite transferências em até 10 segundos. É gratuito para pessoas físicas.",
    
    "o que é cdb": "CDB (Certificado de Depósito Bancário) é um título de renda fixa emitido por bancos. Você empresta dinheiro ao banco e recebe juros. É protegido pelo FGC até R$ 250.000 por CPF/instituição.",
    
    "o que é tesouro direto": "Tesouro Direto é um programa de investimento em títulos públicos federais. É considerado muito seguro pois é garantido pelo Governo Federal. Existem opções prefixadas, pós-fixadas (Selic) e atreladas à inflação (IPCA).",
    
    "o que é selic": "A Taxa Selic é a taxa básica de juros da economia brasileira, definida pelo Banco Central. Ela influencia todas as outras taxas de juros do país e é usada como referência para investimentos e empréstimos.",
    
    "o que é inflação": "Inflação é o aumento generalizado dos preços ao longo do tempo. No Brasil, é medida principalmente pelo IPCA (Índice de Preços ao Consumidor Amplo). Quando a inflação sobe, seu dinheiro perde poder de compra.",
    
    "o que é fgc": "O FGC (Fundo Garantidor de Créditos) protege depositantes e investidores em caso de falência de instituições financeiras. Garante até R$ 250.000 por CPF/instituição em produtos como poupança, CDB, LCI e LCA.",
    
    "o que é reserva de emergência": "Reserva de emergência é um valor guardado para imprevistos (doença, desemprego, etc). Recomenda-se ter de 6 a 12 meses de gastos mensais em investimentos de alta liquidez e baixo risco, como Tesouro Selic ou CDB de liquidez diária.",
    
    "o que é cartão de crédito": "Cartão de crédito é um meio de pagamento que permite comprar agora e pagar depois. Tem data de vencimento da fatura e limite de crédito. ATENÇÃO: os juros do rotativo são os mais altos do mercado!",
    
    "o que é score de crédito": "Score de crédito é uma pontuação (0 a 1000) que indica a probabilidade de você pagar suas contas em dia. Quanto maior o score, melhores condições você consegue em empréstimos e financiamentos.",
    
    "o que é consórcio": "Consórcio é uma forma de compra programada em grupo. Você paga parcelas mensais e pode ser contemplado por sorteio ou lance. Não tem juros, mas tem taxa de administração. Ideal para quem não tem pressa."
}

PRODUTOS_FINANCEIROS = {
    "conta corrente": {
        "descricao": "Conta para movimentação diária do seu dinheiro",
        "vantagens": ["PIX ilimitado", "TED/DOC", "Cartão de débito", "Pagamento de contas"],
        "taxas": "Pode ter tarifa mensal dependendo do pacote"
    },
    "poupança": {
        "descricao": "Investimento tradicional de baixo risco",
        "vantagens": ["Sem taxas", "Liquidez diária", "Garantido pelo FGC", "Isento de IR"],
        "rentabilidade": "70% da Selic quando Selic ≤ 8,5% ou 0,5% + TR quando Selic > 8,5%"
    },
    "cdb": {
        "descricao": "Título de renda fixa emitido por bancos",
        "vantagens": ["Rentabilidade maior que poupança", "Garantido pelo FGC", "Várias opções de prazo"],
        "rentabilidade": "Geralmente 100% a 120% do CDI"
    },
    "tesouro selic": {
        "descricao": "Título público pós-fixado atrelado à Selic",
        "vantagens": ["Muito seguro", "Liquidez diária", "Ideal para reserva de emergência"],
        "rentabilidade": "Acompanha a taxa Selic"
    }
}

# ============================================
# CLASSE PRINCIPAL DO ASSISTENTE
# ============================================

class AssistenteFinanceiro:
    """
    Assistente virtual financeiro com IA generativa.
    Oferece FAQs, simulações e orientações personalizadas.
    """
    
    def __init__(self):
        self.nome_usuario = None
        self.historico_conversa = []
        self.perfil_investidor = None
        self.contexto = {}
        
    def iniciar_sessao(self):
        """Inicia uma nova sessão com o usuário."""
        print("=" * 60)
        print("🏦 BEM-VINDO AO ASSISTENTE FINANCEIRO INTELIGENTE")
        print("=" * 60)
        print("\nOlá! Sou seu assistente financeiro virtual.")
        print("Posso ajudar você com:")
        print("  💬 Dúvidas sobre produtos financeiros")
        print("  📊 Simulações de investimentos")
        print("  💰 Cálculos financeiros")
        print("  📚 Educação financeira")
        print("\nDigite 'ajuda' para ver os comandos disponíveis.")
        print("Digite 'sair' para encerrar.\n")
        
        self.nome_usuario = input("Para começar, qual é o seu nome? ")
        print(f"\nPrazer em conhecê-lo, {self.nome_usuario}! Como posso ajudar?\n")
        
    def mostrar_ajuda(self):
        """Exibe comandos disponíveis."""
        print("\n📋 COMANDOS DISPONÍVEIS:")
        print("-" * 40)
        print("• 'simular investimento' - Calcular rendimentos")
        print("• 'simular empréstimo' - Calcular parcelas")
        print("• 'simular financiamento' - Calcular financiamento")
        print("• 'perfil investidor' - Descobrir seu perfil")
        print("• 'produtos' - Ver produtos disponíveis")
        print("• 'faq' - Ver perguntas frequentes")
        print("• 'ajuda' - Ver este menu")
        print("• 'sair' - Encerrar atendimento")
        print("-" * 40)
        print("Ou faça qualquer pergunta sobre finanças!\n")
        
    def buscar_faq(self, pergunta):
        """Busca resposta no FAQ usando correspondência de palavras-chave."""
        pergunta_lower = pergunta.lower()
        
        for chave, resposta in FAQ_FINANCEIRO.items():
            if chave in pergunta_lower:
                return resposta
                
        # Busca por palavras-chave
        palavras_chave = {
            "pix": "o que é pix",
            "cdb": "o que é cdb",
            "tesouro": "o que é tesouro direto",
            "selic": "o que é selic",
            "inflação": "o que é inflação",
            "fgc": "o que é fgc",
            "emergência": "o que é reserva de emergência",
            "cartão": "o que é cartão de crédito",
            "score": "o que é score de crédito",
            "consórcio": "o que é consórcio"
        }
        
        for palavra, chave_faq in palavras_chave.items():
            if palavra in pergunta_lower:
                return FAQ_FINANCEIRO.get(chave_faq)
                
        return None
        
    def listar_produtos(self):
        """Lista produtos financeiros disponíveis."""
        print("\n🏦 PRODUTOS FINANCEIROS DISPONÍVEIS:")
        print("=" * 50)
        
        for nome, info in PRODUTOS_FINANCEIROS.items():
            print(f"\n📌 {nome.upper()}")
            print(f"   {info['descricao']}")
            print(f"   ✅ Vantagens: {', '.join(info['vantagens'])}")
            if 'rentabilidade' in info:
                print(f"   📈 Rentabilidade: {info['rentabilidade']}")
            if 'taxas' in info:
                print(f"   💲 Taxas: {info['taxas']}")
                
        print("\n" + "=" * 50)
        print("Digite o nome do produto para mais informações.\n")
        
    def simular_investimento(self):
        """Simulador de investimento com juros compostos."""
        print("\n📊 SIMULADOR DE INVESTIMENTO")
        print("-" * 40)
        
        try:
            valor_inicial = float(input("Valor inicial (R$): "))
            aporte_mensal = float(input("Aporte mensal (R$): "))
            taxa_anual = float(input("Taxa de juros anual (%): "))
            periodo_meses = int(input("Período em meses: "))
            
            taxa_mensal = (1 + taxa_anual/100) ** (1/12) - 1
            
            montante = valor_inicial
            total_investido = valor_inicial
            
            for mes in range(periodo_meses):
                montante = montante * (1 + taxa_mensal) + aporte_mensal
                total_investido += aporte_mensal
            
            rendimento = montante - total_investido
            
            print("\n" + "=" * 40)
            print("📈 RESULTADO DA SIMULAÇÃO")
            print("=" * 40)
            print(f"💰 Total investido: R$ {total_investido:,.2f}")
            print(f"📊 Rendimento: R$ {rendimento:,.2f}")
            print(f"🎯 Montante final: R$ {montante:,.2f}")
            print(f"📈 Rentabilidade: {(rendimento/total_investido)*100:.2f}%")
            print("=" * 40 + "\n")
            
        except ValueError:
            print("❌ Erro: Por favor, insira valores numéricos válidos.\n")
            
    def simular_emprestimo(self):
        """Simulador de empréstimo/financiamento."""
        print("\n💳 SIMULADOR DE EMPRÉSTIMO")
        print("-" * 40)
        
        try:
            valor_emprestimo = float(input("Valor do empréstimo (R$): "))
            taxa_mensal = float(input("Taxa de juros mensal (%): ")) / 100
            parcelas = int(input("Número de parcelas: "))
            
            # Cálculo Price (parcelas fixas)
            if taxa_mensal > 0:
                parcela = valor_emprestimo * (taxa_mensal * (1 + taxa_mensal)**parcelas) / ((1 + taxa_mensal)**parcelas - 1)
            else:
                parcela = valor_emprestimo / parcelas
                
            total_pago = parcela * parcelas
            juros_total = total_pago - valor_emprestimo
            
            print("\n" + "=" * 40)
            print("💳 RESULTADO DA SIMULAÇÃO")
            print("=" * 40)
            print(f"💰 Valor do empréstimo: R$ {valor_emprestimo:,.2f}")
            print(f"📅 Parcela mensal: R$ {parcela:,.2f}")
            print(f"💸 Total de juros: R$ {juros_total:,.2f}")
            print(f"💵 Total a pagar: R$ {total_pago:,.2f}")
            print(f"📊 CET aproximado: {(juros_total/valor_emprestimo)*100:.2f}%")
            print("=" * 40 + "\n")
            
        except ValueError:
            print("❌ Erro: Por favor, insira valores numéricos válidos.\n")
            
    def questionario_perfil(self):
        """Questionário para definir perfil de investidor."""
        print("\n📋 QUESTIONÁRIO - PERFIL DO INVESTIDOR")
        print("=" * 50)
        print("Responda às perguntas para descobrir seu perfil.\n")
        
        pontuacao = 0
        
        perguntas = [
            {
                "pergunta": "1. Qual seu objetivo principal ao investir?",
                "opcoes": ["a) Preservar meu patrimônio", "b) Crescimento moderado", "c) Maximizar ganhos"],
                "pontos": [1, 2, 3]
            },
            {
                "pergunta": "2. Como você reagiria se seu investimento caísse 20%?",
                "opcoes": ["a) Venderia tudo imediatamente", "b) Aguardaria recuperação", "c) Compraria mais"],
                "pontos": [1, 2, 3]
            },
            {
                "pergunta": "3. Por quanto tempo pretende deixar o dinheiro investido?",
                "opcoes": ["a) Menos de 1 ano", "b) 1 a 5 anos", "c) Mais de 5 anos"],
                "pontos": [1, 2, 3]
            },
            {
                "pergunta": "4. Qual sua experiência com investimentos?",
                "opcoes": ["a) Nenhuma/Poupança apenas", "b) Renda fixa diversificada", "c) Renda fixa e variável"],
                "pontos": [1, 2, 3]
            },
            {
                "pergunta": "5. Que porcentagem da sua renda você pode investir?",
                "opcoes": ["a) Até 10%", "b) 10% a 30%", "c) Mais de 30%"],
                "pontos": [1, 2, 3]
            }
        ]
        
        for p in perguntas:
            print(f"\n{p['pergunta']}")
            for opcao in p['opcoes']:
                print(f"   {opcao}")
            
            while True:
                resposta = input("Sua resposta (a/b/c): ").lower()
                if resposta in ['a', 'b', 'c']:
                    indice = ['a', 'b', 'c'].index(resposta)
                    pontuacao += p['pontos'][indice]
                    break
                print("❌ Opção inválida. Digite a, b ou c.")
        
        # Definir perfil
        print("\n" + "=" * 50)
        print("📊 SEU PERFIL DE INVESTIDOR")
        print("=" * 50)
        
        if pontuacao <= 7:
            perfil = "CONSERVADOR"
            descricao = "Você prioriza segurança e preservação do patrimônio."
            sugestoes = "Tesouro Selic, CDB de bancos grandes, Poupança"
        elif pontuacao <= 11:
            perfil = "MODERADO"
            descricao = "Você busca equilíbrio entre segurança e rentabilidade."
            sugestoes = "Tesouro IPCA+, CDBs, Fundos multimercado, LCI/LCA"
        else:
            perfil = "ARROJADO"
            descricao = "Você aceita riscos maiores em busca de alta rentabilidade."
            sugestoes = "Ações, Fundos de ações, ETFs, Criptomoedas (com cautela)"
            
        print(f"\n🎯 Seu perfil: {perfil}")
        print(f"📝 {descricao}")
        print(f"💡 Sugestões: {sugestoes}")
        print("=" * 50 + "\n")
        
        self.perfil_investidor = perfil
        
    def processar_mensagem(self, mensagem):
        """Processa a mensagem do usuário e retorna resposta."""
        mensagem_lower = mensagem.lower().strip()
        
        # Comandos especiais
        if mensagem_lower == 'ajuda':
            self.mostrar_ajuda()
            return
            
        if mensagem_lower == 'produtos':
            self.listar_produtos()
            return
            
        if mensagem_lower == 'faq':
            print("\n📚 PERGUNTAS FREQUENTES:")
            for pergunta in FAQ_FINANCEIRO.keys():
                print(f"   • {pergunta}")
            print("\nDigite qualquer pergunta para saber mais.\n")
            return
            
        if 'simular investimento' in mensagem_lower:
            self.simular_investimento()
            return
            
        if 'simular empréstimo' in mensagem_lower or 'simular emprestimo' in mensagem_lower:
            self.simular_emprestimo()
            return
            
        if 'perfil' in mensagem_lower and 'investidor' in mensagem_lower:
            self.questionario_perfil()
            return
            
        # Buscar no FAQ
        resposta_faq = self.buscar_faq(mensagem)
        if resposta_faq:
            print(f"\n💬 {resposta_faq}\n")
            self.historico_conversa.append({
                "pergunta": mensagem,
                "resposta": resposta_faq,
                "timestamp": datetime.now().isoformat()
            })
            return
            
        # Resposta padrão
        print(f"\n🤔 Desculpe, {self.nome_usuario}, não encontrei uma resposta específica.")
        print("Tente perguntar sobre: PIX, CDB, Tesouro Direto, Selic, etc.")
        print("Ou digite 'ajuda' para ver os comandos disponíveis.\n")
        
    def executar(self):
        """Loop principal do assistente."""
        self.iniciar_sessao()
        
        while True:
            try:
                mensagem = input(f"{self.nome_usuario}: ").strip()
                
                if not mensagem:
                    continue
                    
                if mensagem.lower() == 'sair':
                    print(f"\n👋 Obrigado por usar nosso assistente, {self.nome_usuario}!")
                    print("🏦 Volte sempre que precisar de ajuda financeira!")
                    print("=" * 60 + "\n")
                    break
                    
                self.processar_mensagem(mensagem)
                
            except KeyboardInterrupt:
                print("\n\n👋 Sessão encerrada. Até logo!\n")
                break


# ============================================
# EXECUÇÃO PRINCIPAL
# ============================================

if __name__ == "__main__":
    assistente = AssistenteFinanceiro()
    assistente.executar()
