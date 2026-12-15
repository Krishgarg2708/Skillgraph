import React from "react";

type Props = { children: React.ReactNode };
type State = { error: Error | null };

export class ErrorBoundary extends React.Component<Props, State> {
  state: State = { error: null };
  static getDerivedStateFromError(error: Error): State { return { error }; }
  componentDidCatch(error: Error, info: React.ErrorInfo) { console.error("SkillGraph UI error", error, info); }
  render() {
    if (this.state.error) return <main role="alert" className="p-8"><h1>Something went wrong</h1><p>{this.state.error.message}</p><button onClick={() => this.setState({ error: null })}>Try again</button></main>;
    return this.props.children;
  }
}
