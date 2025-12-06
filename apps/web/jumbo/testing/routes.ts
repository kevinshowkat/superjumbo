import {
  GAME,
  GAME_SCORE,
  GROUP,
  USER,
  USER_PROFILE,
  PROP,
  WAGER,
} from "./data";

export const CONNECTED_ROUTE_PROPS = {
  actions: {
    getCurrentUser: undefined,
    getMaxWagerForProp: () => Promise.resolve({ body: { max_wager: 0 } }),
  },
  history: undefined as any,
  location: {
    search: "",
  } as any,
  match: {
    params: {},
  } as any,
  store: {
    formOptions: {
      prop: {
        structured: [],
      },
    },
    gameScore: {
      item: GAME_SCORE,
    },
    games: {
      item: GAME,
      items: [GAME],
    },
    groups: {
      item: GROUP,
      items: [GROUP],
    },
    location: {
      location: undefined,
    },
    stats: {
      stats: [],
    },
    userProfiles: {
      item: USER_PROFILE,
    },
    users: {
      currentUser: USER,
      items: [USER],
    },
    wagers: {
      item: WAGER,
      items: [WAGER],
    },
    props: { item: PROP, items: [PROP] },
  },
};
