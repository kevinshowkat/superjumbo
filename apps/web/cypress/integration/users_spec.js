describe("User account support", () => {
  describe("registration", () => {
    beforeEach(() => {
      cy.visit("/login");
    });

    it("should allow a new user to register", () => {
      const userName = "testuser" + Date.now();
      cy.get('form[id="registration-form"]')
        .find('input[name="username"]')
        .type(userName);
      cy.get('form[id="registration-form"]')
        .find('input[name="password1"]')
        .type("superPassword");
      cy.get('form[id="registration-form"]')
        .find('input[name="password2"]')
        .type("superPassword");
      cy.get('form[id="registration-form"]').submit();
      cy.contains(userName);
    });
  });

  describe("login", () => {
    let userName;
    let password;

    beforeEach(() => {
      userName = "test_user";
      password = "superpassword";
      cy.visit("/login");
    });

    it("should allow a user to log in", () => {
      cy.get('form[id="login-form"]')
        .find('input[name="username"]')
        .type(userName);
      cy.get('form[id="login-form"]')
        .find('input[name="password"]')
        .type(password);
      cy.get('form[id="login-form"]').submit();
      cy.contains(userName);
    });
  });
});
