interface Prop {
  id: number;
  prompt: string;
  multiplier: number;
  result: boolean | null;
  evaluation_details: string;
  user: JumboUser;
}

interface GameScore {
  id: number;
  group?: JumboGroup;
  user?: JumboUser;
  score: number;
  details?: any;
}

interface Game {
  id: number;
  name: string;
  props: Prop[];
  user: JumboUser;
  game_type: string;
  theme: string;
  game_scores: GameScore[];
  prop_creators: number[]; // User IDs
  is_scored: boolean;
  latitude?: number;
  longitude?: number;
  thumbnail?: string;
  end_time: string;
  bar_owned?: boolean;
  requires_code?: boolean;
  code?: string;
  prize?: string;
}

interface Wager {
  id: number;
  prop: number;
  user: number;
  prediction: boolean;
  amount: number;
}

interface StatDefinition {
  name: string;
  game?: number;
  user?: number;
  group?: number;
  prop?: number;
}
