export const USER_PROFILE: JumboUserProfile = {
  group: { id: 1, name: "Test group" },
  is_admin: false,
  is_baller: false,
  is_subscriber: false,
  paypal_username: null,
  referred_by: null,
};

export const USER: JumboUser = {
  id: 1,
  profile: USER_PROFILE,
  username: "test_user",
};

export const PROP: Prop = {
  evaluation_details: "",
  id: 1,
  multiplier: 0,
  prompt: "Prompt",
  result: null,
  user: USER,
};

export const GAME: Game = {
  end_time: "2019-12-31T00:00:00Z",
  game_scores: [],
  game_type: "wis",
  id: 1,
  is_scored: false,
  name: "Test",
  prop_creators: [],
  props: [PROP],
  theme: "Sports",
  user: USER,
};

export const GROUP: JumboGroup = {
  alpha: "",
  id: 1,
  latitude: 0,
  longitude: 0,
  name: "Test group",
  private: false,
  rewards: "",
  scoring: "",
  thumbnail: "",
  users: [],
};

export const WAGER: Wager = {
  amount: 20,
  id: 1,
  prediction: true,
  prop: PROP.id,
  user: USER.id,
};

export const GAME_SCORE: GameScore = {
  details: [{ prop: PROP.id, score: 0 }],
  group: GROUP,
  id: 1,
  score: 10,
  user: undefined,
};
