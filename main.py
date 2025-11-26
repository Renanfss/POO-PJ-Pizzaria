import asyncio
from nicegui import ui

from pizzaria.modelos import PedidoPizza, SaborNaoEscolhidoError
from pizzaria.cozinha import monitorar_forno, caixa_de_comandas

# Inicializa o gerador de comandas 
gerar_comanda = caixa_de_comandas()

@monitorar_forno
async def assar_pizza(pedido: PedidoPizza, label_status, barra_progresso):
    '''
    Função assíncrona que gerencia o fluxo de preparação da pizza.
    Recebe os elementos da interface (label e barra) para atualizá-los em tempo real.
    '''
    try:
        if not pedido.sabor:
            raise SaborNaoEscolhidoError()

        # Resetando visual
        barra_progresso.visible = True
        barra_progresso.value = 0

        # Etapa 1
        label_status.text = f"1/3: Abrindo massa para {pedido.cliente}..."
        await asyncio.sleep(1.5)
        barra_progresso.value = 0.3

        # Etapa 2
        label_status.text = f"2/3: Recheando pizza de {pedido.sabor}..."
        await asyncio.sleep(1.5)
        barra_progresso.value = 0.6

        # Etapa 3
        label_status.text = "3/3: Assando no forno..."
        await asyncio.sleep(2.0)
        barra_progresso.value = 1.0

        # Sucesso
        numero_comanda = gerar_comanda()
        label_status.text = f"✅ Pizza Pronta! Comanda #{numero_comanda}"
        label_status.style('color: green; font-weight: bold')
        ui.notify("Pedido concluído com sucesso!")

    except SaborNaoEscolhidoError as e:
        label_status.text = str(e)
        label_status.style('color: red; font-weight: bold')

    except Exception as e:
        ui.notify(f"Erro inesperado: {e}")

def main():
    '''
    Função principal que monta a Interface Gráfica do Usuário (GUI).
    '''
    with ui.column().classes('w-full items-center'):
        
        # Card principal
        with ui.card().style('width: 400px; padding: 20px'):
            
            ui.label('Pará Lanches - Pizzaria').style('color: #d32f2f; font-size: 24px; font-weight: bold; align-self: center')
            
            # Inputs do pedido
            nome_input = ui.input('Nome do Cliente')
            
            sabor_select = ui.select(
                options=['Mussarela', 'Calabresa', 'Portuguesa', 'Marguerita', 'Vegetariana', 'Sambiquira'], 
                label='Sabor da Pizza'
            )
            
            ui.label('Tamanho:').style('margin-top: 10px; color: gray')
            tamanho_radio = ui.radio(['Pequena', 'Média', 'Grande'], value='Média').props('inline')

            ui.separator()

            # Elementos de feedback
            status_label = ui.label('Aguardando pedido...').style('margin-top: 10px')
            progresso = ui.linear_progress(value=0)
            progresso.visible = False

            async def ao_clicar():
                pedido = PedidoPizza(
                    cliente=nome_input.value,
                    sabor=sabor_select.value,
                    tamanho=tamanho_radio.value
                )
                # Desabilita o botão temporariamente 
                botao.disable()
                await assar_pizza(pedido, status_label, progresso)
                botao.enable()

            botao = ui.button('Enviar para o Forno', on_click=ao_clicar)
            botao.style('width: 100%; margin-top: 15px; background-color: #d32f2f')

    ui.run(title="Pará Lanches - Pizzaria")

if __name__ in {"__main__", "__mp_main__"}:
    main()