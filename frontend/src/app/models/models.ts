export interface User {
    id: number;
    username: string;
    email: string;
    is_authority: boolean;
}

export interface Department {
    id: number;
    name: string;
    description: string;
}

export interface Complaint {
    id?: number;
    user?: User;
    description: string;
    photo: string | File;
    latitude: number;
    longitude: number;
    status: 'OPEN' | 'IN_PROGRESS' | 'RESOLVED';
    department?: number;
    department_name?: string;
    yolo_verified: boolean;
    yolo_labels: string[];
    sentiment_score: number;
    urgency_tag: number;
    priority_score: number;
    votes: number;
    created_at?: string;
}

export interface ResolutionProof {
    id?: number;
    complaint: number;
    after_photo: string | File;
    comments: string;
    resolved_at?: string;
    resolved_by?: number;
}
