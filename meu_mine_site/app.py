from flask import Flask

app = Flask(__name__)

# --- Rota Principal ---
@app.route("/")
def index():
    # Vamos adicionar um pouco de HTML!
    return """
    <h1>Bem-vindo ao Meu Mini-Site!</h1>
    <p>Use a barra de endereços para navegar:</p>
    <ul>
      <li>/sobre</li>
      <li>/contato</li>
    </ul>
    """

# --- ROTA NOVA: Sobre ---
@app.route("/sobre")
def sobre():
    return "<h1>Sobre Nós</h1><p>Esta é a página sobre... nós!</p>"

# --- ROTA NOVA: Contato ---
@app.route("/contato")
def contato():
    return "<h1>Contato</h1><p>Nosso email é professor@escola.com</p>"
import { Navigation } from '@/components/navigation'
import { Footer } from '@/components/footer'
import { Card, CardContent } from '@/components/ui/card'

const galeriaItems = [
  {
    title: 'Pudim Clássico',
    description: 'A receita tradicional que conquistou o Brasil',
    image: '/classic-caramel-flan-pudim-top-view-elegant.jpg',
  },
  {
    title: 'Pudim de Coco',
    description: 'Cremoso e irresistível com toque tropical',
    image: '/coconut-flan-pudim-dessert-slice.jpg',
  },
  {
    title: 'Pudim de Chocolate',
    description: 'Para os amantes de chocolate',
    image: '/chocolate-flan-pudim-rich-dark-dessert.jpg',
  },
  {
    title: 'Pudim de Leite Ninho',
    description: 'Doce e nostálgico',
    image: '/milk-flan-pudim-white-creamy-dessert.jpg',
  },
  {
    title: 'Pudim de Pão',
    description: 'Aproveitando com sabor',
    image: '/bread-pudding-brazilian-caramel-rustic.jpg',
  },
  {
    title: 'Mini Pudins',
    description: 'Perfeitos para festas',
    image: '/mini-flan-pudim-individual-servings-party.jpg',
  },
  {
    title: 'Pudim com Frutas',
    description: 'Frescor e elegância',
    image: '/flan-pudim-with-fresh-fruits-berries-elegant.jpg',
  },
  {
    title: 'Pudim Gourmet',
    description: 'Sofisticação em cada fatia',
    image: '/placeholder.svg?height=400&width=400',
  },
  {
    title: 'Pudim Caseiro',
    description: 'O carinho da vovó',
    image: '/placeholder.svg?height=400&width=400',
  },
]

export default function GaleriaPage() {
  return (
    <>
      <Navigation />
      <main className="min-h-screen">
        <section className="py-12 bg-gradient-to-br from-primary/5 to-accent/5">
          <div className="max-w-7xl mx-auto px-4 sm:px-6 lg:px-8">
            <div className="text-center mb-12">
              <h1 className="text-5xl font-bold mb-4 text-foreground">Galeria de Pudins</h1>
              <p className="text-xl text-muted-foreground max-w-2xl mx-auto leading-relaxed">
                Uma coleção visual das mais deliciosas criações
              </p>
            </div>

            <div className="grid grid-cols-1 md:grid-cols-2 lg:grid-cols-3 gap-6">
              {galeriaItems.map((item, index) => (
                <Card key={index} className="overflow-hidden group hover:shadow-xl transition-all duration-300">
                  <div className="relative h-80 overflow-hidden">
                    <img
                      src={item.image || "/placeholder.svg"}
                      alt={item.title}
                      className="w-full h-full object-cover group-hover:scale-110 transition-transform duration-500"
                    />
                    <div className="absolute inset-0 bg-gradient-to-t from-black/70 via-black/20 to-transparent opacity-0 group-hover:opacity-100 transition-opacity duration-300" />
                    <div className="absolute bottom-0 left-0 right-0 p-6 text-white transform translate-y-6 group-hover:translate-y-0 transition-transform duration-300">
                      <h3 className="text-2xl font-bold mb-2">{item.title}</h3>
                      <p className="text-sm opacity-0 group-hover:opacity-100 transition-opacity duration-300 delay-100">
                        {item.description}
                      </p>
                    </div>
                  </div>
                </Card>
              ))}
            </div>

            {/* Contact Section */}
            <div className="mt-16 bg-card rounded-2xl p-12 text-center">
              <h2 className="text-3xl font-bold mb-4 text-card-foreground">Compartilhe seu Pudim!</h2>
              <p className="text-muted-foreground mb-6 max-w-2xl mx-auto leading-relaxed">
                Fez uma de nossas receitas? Adoraríamos ver sua criação! 
                Enimport { Navigation } from '@/components/navigation'
import { Footer } from '@/components/footer'
import { Card, CardContent } from '@/components/ui/card'

const galeriaItems = [
  {
    title: 'Pudim Clássico',
    description: 'A receita tradicional que conquistou o Brasil',
    image: '/classic-caramel-flan-pudim-top-view-elegant.jpg',
  },
  {
    title: 'Pudim de Coco',
    description: 'Cremoso e irresistível com toque tropical',
    image: '/coconut-flan-pudim-dessert-slice.jpg',
  },
  {
    title: 'Pudim de Chocolate',
    description: 'Para os amantes de chocolate',
    image: '/chocolate-flan-pudim-rich-dark-dessert.jpg',
  },
  {
    title: 'Pudim de Leite Ninho',
    description: 'Doce e nostálgico',
    image: '/milk-flan-pudim-white-creamy-dessert.jpg',
  },
  {
    title: 'Pudim de Pão',
    description: 'Aproveitando com sabor',
    image: '/bread-pudding-brazilian-caramel-rustic.jpg',
  },
  {
    title: 'Mini Pudins',
    description: 'Perfeitos para festas',
    image: '/mini-flan-pudim-individual-servings-party.jpg',
  },
  {
    title: 'Pudim com Frutas',
    description: 'Frescor e elegância',
    image: '/flan-pudim-with-fresh-fruits-berries-elegant.jpg',
  },
  {
    title: 'Pudim Gourmet',
    description: 'Sofisticação em cada fatia',
    image: '/placeholder.svg?height=400&width=400',
  },
  {
    title: 'Pudim Caseiro',
    description: 'O carinho da vovó',
    image: '/placeholder.svg?height=400&width=400',
  },
]

export default function GaleriaPage() {
  return (
    <>
      <Navigation />
      <main className="min-h-screen">
        <section className="py-12 bg-gradient-to-br from-primary/5 to-accent/5">
          <div claimport { Navigation } from '@/components/navigation'
import { Footer } from '@/components/footer'
import { Card, CardContent } from '@/components/ui/card'

const galeriaItems = [
  {
    title: 'Pudim Clássico',
    description: 'A receita tradicional que conquistou o Brasil',
    image: '/classic-caramel-flan-pudim-top-view-elegant.jpg',
  },
  {
    title: 'Pudim de Coco',
    description: 'Cremoso e irresistível com toque tropical',
    image: '/coconut-flan-pudim-dessert-slice.jpg',
  },
  {
    title: 'Pudim de Chocolate',
    description: 'Para os amantes de chocolate',
    image: '/chocolate-flan-pudim-rich-dark-dessert.jpg',
  },
  {
    title: 'Pudim de Leite Ninho',
    description: 'Doce e nostálgico',
    image: '/milk-flan-pudim-white-creamy-dessert.jpg',
  },
  {
    title: 'Pudim de Pão',
    description: 'Aproveitando com sabor',
    image: '/bread-pudding-brazilian-caramel-rustic.jpg',
  },
  {
    title: 'Mini Pudins',
    description: 'Perfeitos para festas',
    image: '/mini-flan-pudim-individual-servings-party.jpg',
  },
  {
    title: 'Pudim com Frutas',
    description: 'Frescor e elegância',
    image: '/flan-pudim-with-fresh-fruits-berries-elegant.jpg',
  },
  {
    title: 'Pudim Gourmet',
    description: 'Sofisticação em cada fatia',
    image: '/placeholder.svg?height=400&width=400',
  },
  {
    title: 'Pudim Caseiro',
    description: 'O carinho da vovó',
    image: '/placeholder.svg?height=400&width=400',
  },
]

export default function GaleriaPage() {
  return (
    <>
      <Navigation />
      <main className="min-h-screen">
        <section className="py-12 bg-gradient-to-br from-primary/5 to-accent/5">
          <div className="max-w-7xl mx-auto px-4 sm:px-6 lg:px-8">
            <div className="text-center mb-12">
              <h1 className="text-5xl font-bold mb-4 text-foreground">Galeria de Pudins</h1>
              <p className="text-xl text-muted-foreground max-w-2xl mx-auto leading-relaxed">
                Uma coleção visual das mais deliciosas criações
              </p>
            </div>

            <div className="grid grid-cols-1 md:grid-cols-2 lg:grid-cols-3 gap-6">
              {galeriaItems.map((item, index) => (
                <Card key={index} className="overflow-hidden group hover:shadow-xl transition-all duration-300">
                  <div className="relative h-80 overflow-hidden">
                    <img
                      src={item.image || "/placeholder.svg"}
                      alt={item.title}
                      className="w-full h-full object-cover group-hover:scale-110 transition-transform duration-500"
                    />
                    <div className="absolute inset-0 bg-gradient-to-t from-black/70 via-black/20 to-transparent opacity-0 group-hover:opacity-100 transition-opacity duration-300" />
                    <div className="absolute bottom-0 left-0 right-0 p-6 text-white transform translate-y-6 group-hover:translate-y-0 transition-transform duration-300">
                      <h3 className="text-2xl font-bold mb-2">{item.title}</h3>
                      <p className="text-sm opacity-0 group-hover:opacity-100 transition-opacity duration-300 delay-100">
                        {item.description}
                      </p>
                    </div>
                  </div>
                </Card>
              ))}
            </div>

            {/* Contact Section */}
            <div className="mt-16 bg-card rounded-2xl p-12 text-center">
              <h2 className="text-3xl font-bold mb-4 text-card-foreground">Compartilhe seu Pudim!</h2>
              <p className="text-muted-foreground mb-6 max-w-2xl mx-auto leading-relaxed">
                Fez uma de nossas receitas? Adoraríamos ver sua criação! 
                Envie uma foto do seu pudim e ele pode aparecer em nossa galeria.
              </p>
              <div className="flex flex-col sm:flex-row gap-4 justify-center">
                <input
                  type="email"
                  placeholder="Seu melhor e-mail"
                  className="px-6 py-3 rounded-lg border border-border bg-background text-foreground focus:outline-none focus:ring-2 focus:ring-primary"
                />
                <button className="px-8 py-3 bg-primary text-primary-foreground rounded-lg font-medium hover:opacity-90 transition-opacity">
                  Enviar Foto
                </button>
              </div>
            </div>
          </div>
        </section>
      </main>
      <Footer />
    </>
  )
}
ssName="max-w-7xl mx-auto px-4 sm:px-6 lg:px-8">
            <div className="text-center mb-12">
              <h1 className="text-5xl font-bold mb-4 text-foreground">Galeria de Pudins</h1>
              <p className="text-xl text-muted-foreground max-w-2xl mx-auto leading-relaxed">
                Uma coleção visual das mais deliciosas criações
              </p>
            </div>

            <div className="grid grid-cols-1 md:grid-cols-2 lg:grid-cols-3 gap-6">
              {galeriaItems.map((item, index) => (
                <Card key={index} className="overflow-hidden group hover:shadow-xl transition-all duration-300">
                  <div className="relative h-80 overflow-hidden">
                    <img
                      src={item.image || "/placeholder.svg"}
                      alt={item.title}
                      className="w-full h-full object-cover group-hover:scale-110 transition-transform duration-500"
                    />
                    <div className="absolute inset-0 bg-gradient-to-t from-black/70 via-black/20 to-transparent opacity-0 group-hover:opacity-100 transition-opacity duration-300" />
                    <div className="absolute bottom-0 left-0 right-0 p-6 text-white transform translate-y-6 group-hover:translate-y-0 transition-transform duration-300">
                      <h3 className="text-2xl font-bold mb-2">{item.title}</h3>
                      <p className="text-sm opacity-0 group-hover:opacity-100 transition-opacity duration-300 delay-100">
                        {item.description}
                      </p>
                    </div>
                  </div>
                </Card>
              ))}
            </div>

            {/* Contact Section */}
            <div className="mt-16 bg-card rounded-2xl p-12 text-center">
              <h2 className="text-3xl font-bold mb-4 text-card-foreground">Compartilhe seu Pudim!</h2>
              <p className="text-muted-foreground mb-6 max-w-2xl mx-auto leading-relaxed">
                Fez uma de nossas receitas? Adoraríamos ver sua criação! 
                Envie uma foto do seu pudim e ele pode aparecer em nossa galeria.
              </p>
              <div className="flex flex-col sm:flex-row gap-4 justify-center">
                <input
                  type="email"
                  placeholder="Seu melhor e-mail"
                  className="px-6 py-3 rounded-lg border border-border bg-background text-foreground focus:outline-none focus:ring-2 focus:ring-primary"
                />
                <button className="px-8 py-3 bg-primary text-primary-foreground rounded-lg font-medium hover:opacity-90 transition-opacity">
                  Enviar Foto
                </button>
              </div>
            </div>
          </div>
        </section>
      </main>
      <Footer />
    </>
  )
}
vie uma foto do seu pudim e ele pode aparecer em nossa galeria.
              </p>
              <div className="flex flex-col sm:flex-row gap-4 justify-center">
                <input
                  type="email"
                  placeholder="Seu melhor e-mail"
                  className="px-6 py-3 rounded-lg border border-border bg-background text-foreground focus:outline-none focus:ring-2 focus:ring-primary"
                />
                <button className="px-8 py-3 bg-primary text-primary-foreground rounded-lg font-medium hover:opacity-90 transition-opacity">
                  Enviar Foto
                </button>
              </div>
            </div>
          </div>
        </section>
      </main>
      <Footer />
    </>
  )
}

if __name__ == "__main__":
    app.run(debug=True)# --- ROTA NOVA: Contato ---
@app.route("/contato")
def contato():
    return "<h1>Contato</h1><p>Nosso email é professor@escola.com</p>"

# --- ROTA DINÂMICA: Perfil ---
# O que estiver em <nome> será passado como argumento para a função perfil()
@app.route("/perfil/<nome>")
def perfil(nome):
    # Usamos um f-string para formatar o HTML com a variável
    return f"<h1>Olá, {nome}!</h1><p>Este é o seu perfil.</p>"


if __name__ == "__main__":
    app.run(debug=True)