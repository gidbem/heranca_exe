from Pagamento import Pagamento
from PagamentoCartao import PagamentoCartao
from PagamentoPix import PagamentoPix

#testando
pagamentos = [PagamentoCartao(), PagamentoPix()]

for pagamento in pagamentos:
    pagamento.processar()


