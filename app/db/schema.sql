create table if not exists users (
    ID integer primary key autoincrement,
    email text unique not null,
    password text not null,
    role text check(role in ('student','company','admin')) not null,
    blacklist integer default 0,
    isVerified integer default 0
);

create table if not exists company (
    ID integer primary key,
    name text not null,
    website text not null,
    description text,

    foreign key(ID) references users(ID)
);

create table if not exists students (
    ID integer primary key,
    name text not null,
    dept text,
    phone text,
    skills text,
    resumePath text,
    cgpa real,

    foreign key(ID) references users(ID)
);

create table if not exists jobPosting(
    ID integer primary key autoincrement,
    companyID integer not null,
    driveName text not null,
    jobTitle text not null,
    jobDescription text,
    eligibility text,
    salaryRange text,
    jobLocation text,
    created_at datetime default current_timestamp,
    deadline datetime not null,
    status text check(status in ('active','expired','cancelled')) default 'active',
    isApproved integer default 0,
    -- -1 = rejected, 0 = pending, 1 = approved

    foreign key(companyID) references company(ID)
);

create table if not exists applications(
    ID integer primary key autoincrement,
    studentID integer not null,
    driveID integer not null,
    status text check(status in ('waiting','accepted','rejected')) default 'waiting',

    foreign key(studentID) references students(ID),
    foreign key(driveID) references jobPosting(ID),
    unique(studentID, driveID)
);

create table if not exists placements(
    ID integer primary key autoincrement,
    acceptedApplicationsID integer not null unique,
    placementDate datetime default current_timestamp,
    packageOffered integer,
    notes text,

    foreign key(acceptedApplicationsID) references applications(ID) on update cascade
);