# Ubiz Car Brasil — documentação funcional do aplicativo de passageiros

O Ubiz Car é uma plataforma de mobilidade urbana que conecta passageiros a motoristas. O passageiro informa um destino, consulta a estimativa e confirma o pedido pelo aplicativo. O motorista recebe solicitações no aplicativo de motorista e pode consultar a distância até o passageiro antes de aceitar. [Ajuda da Ubiz Car](https://www.ubizcar.com.br/ajuda/) · [Aplicativo de motorista](https://play.google.com/store/apps/details?hl=pt-BR&id=br.com.ubizcarbahia.taxi.drivermachine)

## Telas e funcionalidades

| Tela | O que o passageiro pode fazer |
| --- | --- |
| **Início** | Abrir a busca de destino a partir do mapa, acessar os cupons e as notificações, ou entrar no agendamento pelo ícone de calendário. A tela também mostra atalhos para destinos recentes. |
| **Atividade** | Consultar o histórico por mês. A lista mostra data, horário, destino, valor exibido e situação da corrida. As situações observadas foram **Finalizada**, **Cancelada** e **Não atendida**. |
| **Conta** | Consultar o saldo da carteira e acessar cupons, dados pessoais, indicação, cartões, corridas agendadas e ajuda. |
| **Cupons** | Consultar descontos e prazos exibidos e acessar as opções **Aplicar** e **Resgatar cupom**. As regras de cálculo e combinação de descontos não foram verificadas. |
| **Notificações** | Ler avisos e campanhas. A tela mostra datas e marca notificações novas. |

### Aplicativo do passageiro

<img src="https://play-lh.googleusercontent.com/u64ERQHQw3v0_PeUUmaGpk3ttNx6yoodBZK81azz0rh7Mq7_0CwRq__NvM4hmyl1m17UThJ9O8e9Lda8wyOVYA=w526-h296" alt="Captura oficial do aplicativo Ubiz Car Brasil" height="290">

[Capturas oficiais no Google Play](https://play.google.com/store/apps/details?hl=pt-BR&id=br.com.ubizcarbahia.passenger.drivermachine)

### Notificações

<img src="docs/notificacoes.jpeg" alt="Tela de notificações com mensagens datadas e marcadas como novas" width="260">

Captura do aplicativo de passageiros fornecida para este trabalho.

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

O diagrama resume o fluxo do ponto de vista do passageiro. Os desfechos vêm da tela **Atividade**. O tempo de espera e as regras de cancelamento e despacho dependem de verificação adicional.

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

## Evidências técnicas e limites da análise

| Item | O que foi possível verificar |
| --- | --- |
| **Cliente móvel** | O desenvolvedor publica aplicativos distintos para passageiros e motoristas no Google Play. |
| **Mapa** | A captura da tela inicial exibe a marca Google. A interface evidencia o uso de um mapa com essa atribuição. A captura não identifica a API, o SDK ou a versão da integração. |
| **Dados exibidos** | As telas mostram dados de corrida, conta, carteira, cupons e notificações. Elas permitem listar os campos exibidos, mas não revelam o esquema de armazenamento. |
| **Código-fonte, banco de dados, frameworks e APIs internas** | A equipe não teve acesso ao código-fonte. O banco de dados, os frameworks e as chamadas internas da versão analisada permanecem sem verificação. |

### Plataforma Machine

O fundador do Ubiz Car relatou que o serviço migrou para a **Machine** em 2019. A Machine oferece uma plataforma personalizável com aplicativo de passageiros, aplicativo de motoristas e painel de gestão, que as empresas operam sob a própria marca. [Entrevista com o fundador](https://55content.com.br/entrevista/ex-vendedor-de-bolsas-cria-aplicativo-de-mobilidade-que-movimenta-r-10-milhoes-por-mes/) · [Plataforma de mobilidade da Machine](https://drivermachine.com.br/)

A documentação pública da Machine descreve uma API para integrações externas. Entre as operações documentadas estão abrir uma corrida e consultar seu andamento. Essa documentação serve de referência técnica da plataforma. As chamadas e configurações específicas do Ubiz Car não foram inspecionadas. [API da Machine](https://suporte.machine.global/hc/pt-br/articles/14914022418075-API-da-Machine)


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

A Uber publica código de projetos específicos, como o **H3**, uma biblioteca que divide o mapa em células para indexar localizações. Também publica a documentação da **Guest Rides API**, que mostra como uma integração pode consultar uma estimativa, criar uma solicitação e consultar o andamento. São referências para estudar mobilidade. Elas não confirmam a tecnologia interna do Ubiz Car. [Código do H3](https://github.com/uber/h3) · [Fluxo da Guest Rides API](https://developer.uber.com/docs/guest-rides/guest-ride-api-build-guide/overview) · [Consulta de uma viagem](https://developer.uber.com/docs/guest-rides/guest-ride-api-build-guide/on-post)

A Uber explica que seu algoritmo pode processar pedidos em grupos e considerar trânsito, geografia e tempo de espera. O protótipo abaixo permite mudar o estado de um pedido manualmente para demonstrar o fluxo. [Como a Uber combina passageiros e motoristas](https://www.uber.com/us/en/marketplace/matching/)

## Protótipo didático com código para inspeção

O arquivo [`demo_corridas.py`](demo_corridas.py) é uma implementação independente criada para este trabalho. Ele usa a biblioteca padrão do Python para receber HTTP e ler JSON, e o SQLite para guardar solicitações locais. A estimativa usa uma distância informada manualmente e uma tarifa fictícia de R$ 5,00 mais R$ 2,00 por quilômetro. O protótipo registra o estado de cada pedido. O mapa, o despacho automático, a autenticação e o pagamento ficam fora desta demonstração.

| Rota do protótipo | Operação |
| --- | --- |
| `POST /estimativas` | Calcula o preço de demonstração sem gravar uma corrida. |
| `POST /corridas` | Cria uma solicitação e retorna o identificador. |
| `PATCH /corridas/{id}` | Atualiza o estado. Uma transição inválida retorna HTTP 409. |
| `GET /corridas` | Lista os pedidos gravados. |

O esquema está na constante `SCHEMA`. A tabela `corridas` armazena o identificador, origem, destino, distância em metros, estimativa em centavos, estado e data de criação. A função `dados_da_corrida` valida os campos e calcula a estimativa. O método `do_PATCH` consulta `TRANSICOES` antes de aceitar uma mudança.

### Testar no PowerShell

Use Python 3.10 ou posterior. Na pasta extraída do trabalho, inicie a API em um terminal. Ela escuta somente no seu computador e cria o arquivo `corridas-demo.sqlite3`.

```powershell
python demo_corridas.py
```

Em outro terminal PowerShell, consulte uma estimativa, crie uma corrida e avance pelos estados até o fim. O exemplo de 3,2 km retorna 1.140 centavos, ou R$ 11,40.

```powershell
$base = 'http://127.0.0.1:8000'
$trajeto = @{
    origem = 'Praça Central'
    destino = 'Biblioteca Municipal'
    distancia_m = 3200
} | ConvertTo-Json

Invoke-RestMethod "$base/estimativas" -Method Post -ContentType 'application/json; charset=utf-8' -Body $trajeto
$corrida = Invoke-RestMethod "$base/corridas" -Method Post -ContentType 'application/json; charset=utf-8' -Body $trajeto
foreach ($estado in 'aceita', 'em_andamento', 'finalizada') {
    $mudanca = @{ estado = $estado } | ConvertTo-Json
    Invoke-RestMethod "$base/corridas/$($corrida.id)" -Method Patch -ContentType 'application/json' -Body $mudanca
}
Invoke-RestMethod "$base/corridas"
```

## Demonstração para a turma

1. Mostre **Início** e explique o que o passageiro precisa informar para consultar o valor.
2. Percorra o fluxograma e aponte os três resultados que podem aparecer em **Atividade**.
3. Mostre onde ficam **Cupons**, **Notificações** e **Conta**. Se demonstrar no app, pare na estimativa para evitar solicitar uma corrida real.
4. Execute o protótipo local e mostre no código onde a estimativa é calculada e onde a mudança de estado é validada.

## Fontes

- Capturas do aplicativo de passageiros fornecidas para este trabalho, em 4 de dezembro de 2026.
- [Ubiz Car — Central de ajuda](https://www.ubizcar.com.br/ajuda/)
- [Ubiz Car Brasil — Google Play](https://play.google.com/store/apps/details?hl=pt-BR&id=br.com.ubizcarbahia.passenger.drivermachine)
- [Ubiz Car Brasil - Motorista — Google Play](https://play.google.com/store/apps/details?hl=pt-BR&id=br.com.ubizcarbahia.taxi.drivermachine)
