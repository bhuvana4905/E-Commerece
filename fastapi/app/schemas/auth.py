from pydantic import BaseModel, Field, field_validator, model_validator


class LoginRequest(BaseModel):
    email: str | None = Field(default=None, min_length=3, max_length=255)
    username: str | None = Field(default=None, min_length=3, max_length=255)
    password: str = Field(min_length=8, max_length=128)

    @field_validator("email", "username", mode="before")
    @classmethod
    def normalize_identity_field(cls, value: str | None) -> str | None:
        if value is None:
            return None
        normalized = value.strip()
        return normalized or None

    @model_validator(mode="after")
    def validate_identity(self) -> "LoginRequest":
        if self.email and self.username:
            raise ValueError("Provide either email or username, not both")
        if not self.email and not self.username:
            raise ValueError("Either email or username is required")
        return self

    @property
    def identity(self) -> str:
        return self.email or self.username or ""


class TokenResponse(BaseModel):
    access_token: str
    token_type: str = "bearer"
