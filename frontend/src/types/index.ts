// SkillGraph shared frontend domain types.
export type ID = string;
export type ISODate = string;

export type ProficiencyLevel = "beginner" | "developing" | "proficient" | "advanced" | "expert";
export type EvidenceStatus = "draft" | "submitted" | "under_review" | "verified" | "rejected";
export type SkillCategory = "technical" | "professional" | "domain" | "language" | "other";

export interface Skill {
  id: ID;
  name: string;
  slug: string;
  description?: string;
  category: SkillCategory;
  aliases?: string[];
  parent_id?: ID | null;
  created_at?: ISODate;
}

export interface SkillEdge {
  source: ID;
  target: ID;
  relationship: "prerequisite" | "related" | "derived_from" | "used_with";
  weight?: number;
}

export interface SkillGraphData {
  nodes: SkillGraphNode[];
  edges: SkillEdge[];
}

export interface SkillGraphNode {
  id: ID;
  label: string;
  category: SkillCategory;
  proficiency?: number | null;
  confidence?: number | null;
  evidence_count?: number;
  verified?: boolean;
}

export interface Evidence {
  id: ID;
  title: string;
  description?: string;
  source_type: "project" | "course" | "work" | "assessment" | "certificate" | "github" | "other";
  source_url?: string | null;
  status: EvidenceStatus;
  skill_ids: ID[];
  submitted_at?: ISODate;
  verified_at?: ISODate | null;
}

export interface ProficiencyEstimate {
  skill_id: ID;
  score: number;
  level: ProficiencyLevel;
  confidence: number;
  evidence_count: number;
  explanation?: string;
}

export interface UserSummary {
  id: ID;
  name: string;
  email?: string;
  avatar_url?: string | null;
  headline?: string | null;
  role?: string;
}

export interface ApiError {
  code: string;
  message: string;
  details?: unknown;
}
