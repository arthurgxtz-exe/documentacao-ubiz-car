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

### Cupons no aplicativo do passageiro

<img src="docs/cupons.png" alt="Tela do Ubiz Car com cupom de valor fixo, cupom percentual e botões para aplicar e resgatar" width="260">

A tela exibe um desconto em valor fixo e outro em porcentagem, com a validade de cada oferta. Os identificadores dos cupons foram ocultados na imagem.

### Notificações

<img src="docs/notificacoes.jpeg" alt="Tela de notificações com mensagens datadas e marcadas como novas" width="260">

A tela organiza os avisos por data e identifica as mensagens novas.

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

## Componentes do sistema

| Componente | Função |
| --- | --- |
| **Aplicativo do passageiro** | Reúne a busca de destino, a estimativa, o pedido e o histórico de corridas. |
| **Aplicativo do motorista** | Recebe solicitações e permite consultar a distância até o passageiro antes de aceitar. |
| **Mapa** | A tela inicial apresenta um mapa com atribuição ao Google e um marcador de localização. |
| **Conta e comunicação** | O passageiro acompanha o saldo da carteira, consulta cupons e recebe avisos no aplicativo. |

### Plataforma Machine

O fundador do Ubiz Car relatou que o serviço migrou para a **Machine** em 2019. A Machine oferece uma plataforma personalizável com aplicativo de passageiros, aplicativo de motoristas e painel de gestão, que as empresas operam sob a própria marca. [Entrevista com o fundador](https://55content.com.br/entrevista/ex-vendedor-de-bolsas-cria-aplicativo-de-mobilidade-que-movimenta-r-10-milhoes-por-mes/) · [Plataforma de mobilidade da Machine](https://drivermachine.com.br/)

A Machine disponibiliza uma API de integração para sistemas externos. As operações de estimativa, criação e acompanhamento de corridas estão resumidas abaixo. [API da Machine](https://suporte.machine.global/hc/pt-br/articles/14914022418075-API-da-Machine)

### Operações da API de integração

| Operação | Método e rota da Machine | Comportamento documentado |
| --- | --- | --- |
| Estimar | `POST /api/v2/integracao/corridas/estimativas` | Recebe endereços ou coordenadas e pode calcular tempo, distância e preço por categoria. Se houver um cupom informado, o valor estimado pode incluir o desconto. [Estimar corrida](https://docs.machine.global/pages/v2/referencia/corridas/endpoint/post-estimativas) |
| Criar | `POST /api/v2/integracao/corridas` | Registra uma solicitação de corrida. [Criar corrida](https://docs.machine.global/pages/v2/referencia/corridas/endpoint/post-criar) |
| Acompanhar | `GET /api/v2/integracao/corridas/{id}/status` | Consulta o andamento da solicitação pelo identificador. A Machine também oferece webhooks para avisar sistemas integrados sobre eventos como o aceite e a chegada do motorista. [Consultar status](https://docs.machine.global/pages/v2/referencia/corridas/endpoint/get-status) · [Webhooks](https://docs.machine.global/pages/v2/referencia/webhooks/sobre) |

### Regras que a central pode configurar

| Recurso | O que a Machine permite configurar |
| --- | --- |
| **Despacho** | A central pode distribuir a solicitação por proximidade, por fila em um ponto de apoio ou por área. No modo por proximidade, pode priorizar tempo estimado de chegada ou distância. Se ninguém aceitar após o ciclo configurado, a solicitação vai para a lista de pendentes da central. [Configuração do despacho](https://suporte.machine.global/hc/pt-br/articles/19467333796635-Como-configurar-o-despacho) · [Funcionamento do despacho](https://suporte.machine.global/hc/pt-br/articles/19467448429595-Funcionamento-do-Despacho) |
| **Agendamento** | A central escolhe as categorias que aceitam reservas, a antecedência mínima para agendar e quando o pedido deve ser enviado ao motorista. A tela **Corridas agendadas** foi observada no app do Ubiz Car. [Agendamento na Machine](https://suporte.machine.global/hc/pt-br/articles/115005472448-Agendamento-de-Corridas-Programadas) |
| **Cupons** | A central pode configurar desconto fixo ou percentual, prazo de validade, formas de pagamento elegíveis e limite de uso. As capturas do Ubiz Car mostram descontos fixos e percentuais. [Cupons promocionais na Machine](https://suporte.machine.global/hc/pt-br/articles/115003968834-Cupons-Promocionais) |

## Referências de engenharia da Uber

A **Guest Rides API** da Uber permite comparar as etapas de estimativa, solicitação e acompanhamento entre plataformas de mobilidade. O **H3**, publicado pela Uber, exemplifica como localizações podem ser indexadas em células hexagonais. [Fluxo da Guest Rides API](https://developer.uber.com/docs/guest-rides/guest-ride-api-build-guide/overview) · [Código do H3](https://github.com/uber/h3)

A Uber descreve também como agrupa solicitações próximas para considerar fatores como trânsito, geografia e tempo de espera. [Como a Uber combina passageiros e motoristas](https://www.uber.com/us/en/marketplace/matching/)

## Demonstração para a turma

1. Mostre **Início** e explique o que o passageiro precisa informar para consultar o valor.
2. Percorra o fluxograma e aponte os três resultados que podem aparecer em **Atividade**.
3. Mostre onde ficam **Cupons**, **Notificações** e **Conta**. Se demonstrar no app, pare na estimativa para evitar solicitar uma corrida real.
4. Mostre na documentação da Machine as operações de estimativa, solicitação e acompanhamento.

## Metodologia e fontes

O estudo foi realizado a partir da observação das telas do Ubiz Car Brasil e da documentação pública da Machine. A Uber foi usada como referência comparativa. A análise técnica descreve a integração documentada pela Machine, com foco nas operações de corrida.

- Capturas do aplicativo de passageiros fornecidas para este trabalho, em 4 de dezembro de 2026.
- [Ubiz Car — Central de ajuda](https://www.ubizcar.com.br/ajuda/)
- [Ubiz Car Brasil — Google Play](https://play.google.com/store/apps/details?hl=pt-BR&id=br.com.ubizcarbahia.passenger.drivermachine)
- [Ubiz Car Brasil - Motorista — Google Play](https://play.google.com/store/apps/details?hl=pt-BR&id=br.com.ubizcarbahia.taxi.drivermachine)
