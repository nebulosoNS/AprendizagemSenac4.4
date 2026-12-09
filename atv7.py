class Pagamento:
    def processar_pagamento(self):
        pass

class PagamentoPix(Pagamento):
    def processar_pagamento(self):
        print("pagamento realizado via pixxx")


class PagamentoCartao(Pagamento):
    def processar_pagamento(self):
        print("Pagamento realizado via cartaoooooooooooooooooooooooo")

class PagamentoBoleto(Pagamento):
    def processar_pagamento(self):
        print("boleto gerado")


pagamentos = [
    PagamentoPix(),
    PagamentoCartao(),
    PagamentoBoleto()
]

for Pagamento in pagamentos:
    Pagamento.processar_pagamento()