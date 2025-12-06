describe("Game management", () => {
  let gameName;

  beforeEach(() => {
    cy.login("test_user", "superpassword");
    gameName = "Test Game" + Date.now();
  });

  describe("creation", () => {
    it("should create a new game", () => {
      cy.visit("/create-game");
      cy.get('input[name="name"]').type(gameName);
      cy.get("form").submit();
      cy.url().should("include", "/game/");
      cy.contains(gameName);
    });

    it("should use the current location if possible", () => {
      // NOTE: This tests requires you set permissions at least once.
      cy.visit("/create-game");
      cy.get('input[name="name"]').type(gameName);
      cy.get("#current-location-button").click();
      cy.get("form").submit();
      cy.contains(gameName);
      // See if it shows up in near by games
      cy.visit("/");
      cy.get("#nearby-games").contains(gameName);
    });
  });

  describe("creating props", () => {
    beforeEach(() => {
      cy.createGame(gameName).then(gameId => {
        cy.visit(`/game/${gameId}/create-prop/`);
      });
    });

    it("should create a new prop", () => {
      cy.get('input[name="expression-1"][value="nfl_team_expression"]').click();
      cy.get('select[name="values-1-0"]').select("Arizona Cardinals");
      cy.get('select[name="values-1-1"]').select("Score");

      cy.get('input[name="expression-2"][value="nfl_team_expression"]').click();
      cy.get('select[name="values-2-0"]').select("Atlanta Falcons");
      cy.get('select[name="values-2-1"]').select("Score");
      cy.get("#structured-prop-form").submit();
      // We should redirect back to the game page and see a single prop has been created.
      cy.contains("Total Props: 1").should("exist");
    });
  });

  describe("betting", () => {
    beforeEach(() => {
      cy.createGameAndProps(gameName, 2).then(gameId => {
        cy.visit(`/game/${gameId}/play/`);
      });
    });

    it("should show the betting limit", () => {
      cy.contains("💰: 100").should("exist");
    });

    it("should allow placing a bet, and the limit should go down", () => {
      cy.contains("Yes").click();
      cy.get("form").submit();
      // Now we've bet half of our points (the default amount) we should only have 50 left.
      cy.contains("💰: 50").should("exist");
    });
  });
});
