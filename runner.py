import unittest
import sys

class TestResult(unittest.TextTestResult):
    def __init__(self, stream, descriptions, verbosity):
        super().__init__(stream, descriptions, verbosity)
        self.stream = stream

    def addSuccess(self, test):
        # Substitui o ponto (.) por SUCCESS
        self.stream.write(f"{test._testMethodName}: SUCCESS\n")
        self.stream.flush()

    def addFailure(self, test, err):
        # Captura falhas de asserção (Wrong Answer)
        exctype, value, tb = err
        mensagem = str(value)
        
        # Tenta extrair estatísticas de estresse se o teste forneceu
        porcentagem_erro = ""
        if "divergencias:" in mensagem:
            try:
                # Recupera o cálculo de % injetado na msg do assert
                porcentagem_erro = " (" + mensagem.split("divergencias:")[1].strip() + ")"
            except:
                pass
                
        self.stream.write(f"{test._testMethodName}: WRONG ANSWER{porcentagem_erro}\n")
        self.stream.flush()

    def addError(self, test, err):
        # Captura exceções não tratadas, quebras de sintaxe ou crash (Runtime Error)
        self.stream.write(f"{test._testMethodName}: RUNTIME ERROR\n")
        self.stream.flush()

class TestRunner(unittest.TextTestRunner):
    """Runner customizado para forçar o uso do resultado customizado."""
    def _makeResult(self):
        return TestResult(self.stream, self.descriptions, self.verbosity)

def executar_testes(classe_teste):
    """Função auxiliar para rodar a classe de teste com a nova saída."""
    suite = unittest.TestLoader().loadTestsFromTestCase(classe_teste)
    TestRunner(stream=sys.stdout, verbosity=0).run(suite)