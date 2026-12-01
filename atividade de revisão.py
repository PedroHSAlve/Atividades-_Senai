

class Lampada:
    def __init__(self, cor, watts):
        self.cor = cor
        self.watts = watts
        self.ligada = True
    def ligar(self):
        self.ligada = True
        print(f"Lâmpada {self.cor} ligada!")
    def desligar(self):
        self.ligada = False
        print(f"Lâmpada {self.cor} desligada!")
    def exibir(self):
        estado = "ligada" if self.ligada else "desligada"
        print(f"Lâmpada {self.cor} ({self.watts}W) está {estado}.")

l1 = Lampada("Vermelho", 25.000)
l2 = Lampada("Violeta", 5.500)


l1.exibir()

l2.exibir()
class Turma:
    def __init__(self, nome_turma):
        self.nome_turma = nome_turma
        self.alunos = []
        self.notas = []

    def adicionar_aluno(self, nome, nota):
        self.alunos.append(nome)
        self.notas.append(nota)

    def media_turma(self):
        if not self.notas:
            return 0.0
        return sum(self.notas) / len(self.notas)

    def melhor_aluno(self):
        if not self.notas:
            return None
        maior_nota = max(self.notas)
        indice = self.notas.index(maior_nota)
        return self.alunos[indice]

    def exibir_turma(self):
        print(f"--- Turma: {self.nome_turma} ---")
        if not self.alunos:
            print("Nenhum aluno cadastrado.")
            return
        
        for aluno, nota in zip(self.alunos, self.notas):
            print(f"Aluno: {aluno} | Nota: {nota:.1f}")


# Exemplo de uso:
turma_a = Turma("3º Ano B")
turma_a.adicionar_aluno("Ana", 8.5)
turma_a.adicionar_aluno("Bruno", 7.0)
turma_a.adicionar_aluno("Carla", 9.8)

turma_a.exibir_turma()
print(f"Média da turma: {turma_a.media_turma():.2f}")
print(f"Melhor aluno(a): {turma_a.melhor_aluno()}")