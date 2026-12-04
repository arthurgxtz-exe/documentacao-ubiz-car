# Ubiz Car Brasil — análise funcional do sistema de corridas

O Ubiz Car é uma plataforma de mobilidade urbana que conecta passageiros a motoristas. O passageiro informa um destino, consulta a estimativa e confirma o pedido pelo aplicativo. O motorista recebe solicitações no aplicativo de motorista e pode consultar a distância até o passageiro antes de aceitar. [Ajuda da Ubiz Car](https://www.ubizcar.com.br/ajuda/) · [Aplicativo de motorista](https://play.google.com/store/apps/details?hl=pt-BR&id=br.com.ubizcarbahia.taxi.drivermachine)

## Telas e funcionalidades

| Tela | O que o passageiro pode fazer |
| --- | --- |
| **Início** | Abrir a busca de destino a partir do mapa, acessar os cupons e as notificações, ou entrar no agendamento pelo ícone de calendário. A tela também mostra atalhos para destinos recentes. |
| **Atividade** | Consultar o histórico por mês. A lista mostra data, horário, destino, valor exibido e situação da corrida. As situações observadas foram **Finalizada**, **Cancelada** e **Não atendida**. |
| **Conta** | Consultar o saldo da carteira e acessar cupons, dados pessoais, indicação, cartões, corridas agendadas e ajuda. |
| **Cupons** | Consultar o valor e a validade dos descontos disponíveis, aplicar um cupom ou resgatar um novo código. |
| **Notificações** | Ler avisos e campanhas. A tela mostra datas e marca notificações novas. |

### Início, Atividade e Conta

| Início | Atividade | Conta |
| --- | --- | --- |
| <img src="docs/inicio.png" alt="Início do Ubiz Car com busca de destino e agendamento" width="210"> | <img src="docs/atividade.png" alt="Histórico com corridas finalizadas, canceladas e não atendidas" width="210"> | <img src="docs/conta.png" alt="Menu Conta com carteira, cupons, cartões, corridas agendadas e ajuda" width="210"> |

As capturas foram editadas para ocultar a localização, os destinos, os horários e valores das corridas e os dados de perfil. Na aba **Atividade**, os estados das solicitações continuam visíveis para comparação com o fluxograma.

### Cupons e Notificações

| Cupons | Notificações |
| --- | --- |
| <img src="docs/cupons.png" alt="Tela do Ubiz Car com cupom de valor fixo, cupom percentual e botões para aplicar e resgatar" width="210"> | <img src="docs/notificacoes.jpeg" alt="Tela de notificações com mensagens datadas e marcadas como novas" width="210"> |

Em **Cupons**, os descontos aparecem em valor fixo ou porcentagem, com a validade de cada oferta. Os identificadores dos cupons foram ocultados. Em **Notificações**, os avisos são organizados por data e as mensagens novas aparecem destacadas.

## Fluxo principal de uma corrida

1. O passageiro abre **Buscar destino** e informa para onde quer ir.
2. O aplicativo exibe a estimativa. As formas de pagamento disponíveis são apresentadas na solicitação e podem variar conforme a cidade.
3. Se decidir seguir, o passageiro confirma o pedido e aguarda o atendimento.
4. O motorista recebe a solicitação no aplicativo próprio. Com o atendimento confirmado, o passageiro pode visualizar os dados do motorista e do veículo e acompanhar a aproximação pelo mapa.
5. O passageiro pode consultar o resultado da solicitação em **Atividade**. O histórico inclui corridas finalizadas, canceladas e não atendidas.

[Ajuda da Ubiz Car](https://www.ubizcar.com.br/ajuda/) · [Identificação do motorista e do veículo](https://www.ubizcar.com.br/) · [Aplicativo de passageiros](https://play.google.com/store/apps/details?hl=pt-BR&id=br.com.ubizcarbahia.passenger.drivermachine)

```mermaid
flowchart TD
    Busca["Passageiro informa o destino"] --> Estimativa["App mostra a estimativa"]
    Estimativa --> Confirma{"Passageiro confirma?"}
    Confirma -->|Não| Volta["Encerra ou volta à busca"]
    Confirma -->|Sim| Solicita["Pedido de corrida"]
    Solicita --> Atendimento{"Qual foi o desfecho?"}
    Atendimento -->|Concluída| Finalizada["Finalizada"]
    Atendimento -->|Cancelada| Cancelada["Cancelada"]
    Atendimento -->|Sem atendimento| SemAtendimento["Não atendida"]
    Finalizada --> Historico["Consulta em Atividade"]
    Cancelada --> Historico
    SemAtendimento --> Historico
```

Os três desfechos do fluxograma correspondem aos estados exibidos na aba **Atividade**.

### Vídeo do fluxo de corrida

A demonstração da interface da Machine mostra a escolha do destino, a confirmação do pedido, o aceite pelo motorista e a avaliação ao fim da viagem.

<img src="docs/fluxo-machine.gif" alt="Demonstração animada do fluxo de corrida entre passageiro e motorista na interface da Machine" width="420">

[Abrir ou baixar o vídeo em resolução original](docs/MobilidadeFlow.webm)

## Navegação do passageiro

```mermaid
flowchart LR
    App["Ubiz Car Brasil"] --> Inicio["Início"]
    App --> Atividade["Atividade"]
    App --> Conta["Conta"]
    Inicio --> Busca["Buscar destino"]
    Inicio --> Notificacoes["Notificações"]
    Inicio --> Cupons["Cupons"]
    Atividade --> Historico["Histórico de corridas"]
    Conta --> Carteira["Carteira e cartões"]
    Conta --> Agendadas["Corridas agendadas"]
    Conta --> Cupons
    Conta --> Ajuda["Ajuda"]
```

## API da Machine

A **Machine** lista o Ubiz Car entre os aplicativos que usam sua plataforma. A API pública de integração da Machine documenta três operações do fluxo de corridas. [Plataforma de mobilidade da Machine](https://drivermachine.com.br/)

| Operação | Rota | Como funciona |
| --- | --- | --- |
| Estimar | `POST /api/v2/integracao/corridas/estimativas` | Recebe origem e destino como endereços ou coordenadas. A resposta inclui a duração em minutos e a distância em quilômetros. Com `multicategorias` ativado, retorna também o preço estimado por categoria. [Documentação](https://docs.machine.global/pages/v2/referencia/corridas/endpoint/post-estimativas) |
| Solicitar | `POST /api/v2/integracao/corridas` | Registra o pedido com dados do passageiro e do trajeto. A resposta devolve o identificador `id_mch`, usado para consultar a corrida. [Documentação](https://docs.machine.global/pages/v2/referencia/corridas/endpoint/post-criar) |
| Acompanhar | `GET /api/v2/integracao/corridas/{id}/status` | Retorna o estado atual. Em centrais habilitadas, também informa a fase do atendimento e os horários de aproximação e chegada do motorista. [Documentação](https://docs.machine.global/pages/v2/referencia/corridas/endpoint/get-status) |

A Machine também oferece **webhooks**. Uma integração cadastrada pode receber um aviso quando a corrida muda de estado, sem fazer consultas repetidas. Alguns exemplos são `A` para aceita, `E` para em andamento, `C` para cancelada e `F` para finalizada. [Eventos e estados da corrida](https://docs.machine.global/pages/v2/referencia/webhooks/sobre)
