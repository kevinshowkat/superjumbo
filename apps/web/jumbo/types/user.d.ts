interface SimpleGroup {
  id: number;
  name: string;
}

interface JumboUserProfile {
  group: SimpleGroup;
  is_admin: boolean;
  is_baller: boolean;
  is_subscriber: boolean;
  paypal_username: string | null;
  referred_by: string | null;
}

interface JumboUser {
  username: string;
  id: number;
  profile: JumboUserProfile;
}

interface SimpleProfile {
  username: string;
  id: number;
}

interface JumboGroup {
  id: number;
  name: string;
  user?: number; // Owner
  users: SimpleProfile[]; // Members
  alpha: string;
  rewards: string;
  scoring: string;
  latitude: number;
  longitude: number;
  thumbnail: string;
  private: boolean;
}
