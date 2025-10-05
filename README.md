````markdown
# API de Simulação de Impacto de Asteroides

Esta API permite simular impactos de asteroides, calcular trajetórias, energia de impacto, raio de crateras, velocidade, datas de detecção e região atingida.  
Utiliza dados de asteroides reais obtidos via API da NASA.

---

## Pré-requisitos

- Python 3.10 ou superior
- `pip` instalado
- Conta na NASA para obter a chave da API (API Key)

---

## 1. Obtendo a chave da API da NASA

1. Acesse [https://api.nasa.gov/](https://api.nasa.gov).  
2. Clique em **Sign Up** e crie uma conta gratuita.  
3. Após confirmar seu e-mail, faça login e acesse [https://api.nasa.gov/](https://api.nasa.gov) para gerar sua chave (API Key).  
4. Copie a chave gerada, você precisará para configurar a aplicação.

---

## 2. Configurando a aplicação

1. Clone ou baixe o repositório da API.
2. Crie um arquivo `.env` na raiz do projeto com a variável:

```env
NASA_API_KEY=SUA_CHAVE_AQUI
````

3. Instale as dependências:

```bash
pip install -r requirements.txt
```

## 3. Rodando a aplicação

Para rodar a aplicação em ambiente de desenvolvimento:

```bash
uvicorn app:app --reload
```

* A aplicação será iniciada em: `http://127.0.0.1:8000`
* A documentação automática estará disponível em: `http://127.0.0.1:8000/docs`

---

## 4. Rotas da API

### **Simulação** (`/simulation`)

1. **Simulação do usuário**

   * `POST /simulation/user-simulation`
   * Corpo JSON:

     ```json
     {
       "asteroid_name": "Simulado-Ferroso",
       "diametro_m": 300.0,
       "angulo": 45.0,
       "velocidade_km_s": 20.0,
       "massa_kg": 2e9,
       "composicao": "Ferroso",
       "lat": -15.0,
       "lon": -47.0
     }
     ```

2. **Trajetória do asteroide**

   * `POST /simulation/trajectory`
   * Parâmetros: `meteoro` (JSON), `angulo`, `velocidade`, `massa`, `composicao` (Query)

3. **Raio da cratera**

   * `POST /simulation/crater-radius`
   * Mesmos parâmetros de `/trajectory`

4. **Energia do impacto**

   * `POST /simulation/impact-energy`
   * Mesmos parâmetros de `/trajectory`

5. **Velocidade do asteroide**

   * `POST /simulation/velocity`
   * Parâmetros: `meteoro`, `angulo`, `velocidade`

6. **Região atingida**

   * `POST /simulation/impact-region`
   * Parâmetros: `meteoro`, `angulo`, `velocidade`

7. **Data de detecção**

   * `POST /simulation/detection-date`
   * Parâmetros: `meteoro`, `angulo`, `velocidade`

8. **Possível data de impacto**

   * `POST /simulation/possible-impact-date`
   * Parâmetros: `meteoro`, `angulo`, `velocidade`

9. **Simulação completa**

   * `POST /simulation/full-simulation`
   * Parâmetros: `meteoro`, `angulo`, `velocidade`, `massa`, `composicao`

---

### **Asteroides** (`/asteroids`)

1. **Listar asteroides**

   * `GET /asteroids/list`
   * Parâmetros (Query): `start_date`, `end_date` (opcional)

2. **Pesquisar por data**

   * `GET /asteroids/search/date`
   * Parâmetros: `start_date`, `end_date`

3. **Pesquisar por nome**

   * `GET /asteroids/search/name`
   * Parâmetro: `name`

4. **Pesquisar por velocidade**

   * `GET /asteroids/search/velocity`
   * Parâmetros: `min_velocity`, `max_velocity` (opcional)

---

## 5. Observações

* O ID de cada simulação é o **nome do asteroide**.
* Todas as simulações podem ser feitas usando asteroides existentes obtidos da NASA.
* As rotas aceitam parâmetros para composição, massa, velocidade e ângulo, permitindo ajustes personalizados.