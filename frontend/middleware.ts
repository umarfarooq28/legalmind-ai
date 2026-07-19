import { NextRequest, NextResponse } from "next/server";

export default function middleware(request: NextRequest) {
    const token = request.cookies.get("access_token")?.value;

    const isPublicRoute = 
        request.nextUrl.pathname.startsWith("/loginpage") ||
        request.nextUrl.pathname.startsWith("/register");

    if (!isPublicRoute && !token) {
        return NextResponse.redirect(new URL("/loginpage", request.url));
    }

    return NextResponse.next();
}

export const config = {
    matcher: [
        "/((?!_next/static|_next/image|favicon.ico|.*\\.js|.*\\.css|.*\\.png|.*\\.woff2).*)",
    ],
};