import type { MetadataRoute } from "next";

// Daily Digest is a sign-in-only app for friends. Nothing on it is meant to be indexed.
export default function robots(): MetadataRoute.Robots {
  return {
    rules: { userAgent: "*", disallow: "/" },
  };
}
