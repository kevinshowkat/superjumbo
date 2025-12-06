const API_BASE = "http://127.0.0.1:8000";

const postWithAuth = (url, body) => {
  const token = localStorage.getItem("api-token");
  return cy.request({
    url: `${API_BASE}${url}`,
    method: "POST",
    headers: {
      Authorization: token ? `Token ${token}` : ""
    },
    body
  });
};

Cypress.Commands.add("login", (username, password) => {
  postWithAuth("/api/auth/login/", { username, password }).then(response => {
    localStorage.setItem("api-token", response.body.key);
  });
});

Cypress.Commands.add("createGame", name => {
  postWithAuth("/api/games", { name }).then(response => {
    return response.body.id;
  });
});

Cypress.Commands.add(
  "createGameAndProps",
  (name, numberOfProps = 1) => {
    return cy.createGame(name).then(gameId => {
      return cy
        .wrap(new Array(numberOfProps))
        .each((num, i) => {
          return postWithAuth("/api/props", {
            game: gameId,
            config: { prompt: `Test Prop ${i}` },
            prop_type: "hrd"
          });
        })
        .then(() => gameId);
    });
  }
);
