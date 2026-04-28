from Pagamento import Pagamento
class PagamentoPix(Pagamento):
    def processar(self):
        print('Gerando QR Code...')
