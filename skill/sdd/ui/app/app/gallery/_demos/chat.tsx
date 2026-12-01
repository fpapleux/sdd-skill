"use client"

import * as React from "react"
import {
  CircleCheckIcon,
  FileCodeIcon,
  GitBranchIcon,
  SearchIcon,
  XIcon,
} from "lucide-react"

import { notify } from "@/components/patterns"
import {
  Attachment,
  AttachmentAction,
  AttachmentActions,
  AttachmentContent,
  AttachmentDescription,
  AttachmentMedia,
  AttachmentTitle,
} from "@/components/ui/attachment"
import { Avatar, AvatarFallback } from "@/components/ui/avatar"
import { Bubble, BubbleContent, BubbleGroup } from "@/components/ui/bubble"
import {
  CodeBlock,
  CodeBlockActions,
  CodeBlockContent,
  CodeBlockCopyButton,
  CodeBlockHeader,
  CodeBlockLine,
  CodeBlockTitle,
} from "@/components/ui/code-block"
import { Marker, MarkerContent, MarkerIcon } from "@/components/ui/marker"
import {
  Message,
  MessageAvatar,
  MessageContent,
  MessageFooter,
} from "@/components/ui/message"
import {
  MessageScroller,
  MessageScrollerButton,
  MessageScrollerContent,
  MessageScrollerItem,
  MessageScrollerProvider,
  MessageScrollerViewport,
} from "@/components/ui/message-scroller"
import {
  Questionnaire,
  QuestionnaireActions,
  QuestionnaireChoice,
  QuestionnaireChoices,
  QuestionnaireDescription,
  QuestionnaireError,
  QuestionnaireItem,
  QuestionnaireNext,
  QuestionnairePrevious,
  QuestionnaireProgress,
  QuestionnaireSubmit,
  QuestionnaireTitle,
} from "@/components/ui/questionnaire"
import { Trace, TraceIcon, TraceLine, TraceTitle } from "@/components/ui/trace"

import { Demo } from "./demo"

const code = `export function greet(name: string) {
  return \`Hello, \${name}\`
}`

const questions = [
  {
    name: "size",
    title: "How big is your team?",
    description: "Pick one.",
    choices: [
      { label: "Just me", value: "one" },
      { label: "2 to 10", value: "small" },
      { label: "More than 10", value: "large" },
    ],
  },
  {
    name: "goal",
    title: "What do you want to do first?",
    description: "Pick one.",
    choices: [
      { label: "Invite people", value: "invite" },
      { label: "Import data", value: "import" },
    ],
  },
] as const

export function ChatDemos() {
  return (
    <>
      <Demo name="Message and bubble" use="One turn of a conversation.">
        <Message align="end">
          <MessageAvatar>
            <Avatar>
              <AvatarFallback>ME</AvatarFallback>
            </Avatar>
          </MessageAvatar>
          <MessageContent>
            <Bubble>
              <BubbleContent>Can you check the build?</BubbleContent>
            </Bubble>
            <MessageFooter>Delivered</MessageFooter>
          </MessageContent>
        </Message>
        <Message>
          <MessageAvatar>
            <Avatar>
              <AvatarFallback>AI</AvatarFallback>
            </Avatar>
          </MessageAvatar>
          <MessageContent>
            <BubbleGroup>
              <Bubble variant="muted">
                <BubbleContent>On it.</BubbleContent>
              </Bubble>
              <Bubble variant="muted">
                <BubbleContent>The build passes.</BubbleContent>
              </Bubble>
            </BubbleGroup>
          </MessageContent>
        </Message>
      </Demo>
      <Demo name="Message scroller" use="The scrolling list of a conversation.">
        <MessageScrollerProvider>
          <MessageScroller>
            <MessageScrollerViewport>
              <MessageScrollerContent>
                {["First message", "Second message", "Third message"].map(
                  (text) => (
                    <MessageScrollerItem key={text}>
                      <Message>
                        <MessageContent>
                          <Bubble variant="muted">
                            <BubbleContent>{text}</BubbleContent>
                          </Bubble>
                        </MessageContent>
                      </Message>
                    </MessageScrollerItem>
                  )
                )}
              </MessageScrollerContent>
            </MessageScrollerViewport>
            <MessageScrollerButton />
          </MessageScroller>
        </MessageScrollerProvider>
      </Demo>
      <Demo name="Marker" use="A system note or divider in a conversation.">
        <Marker>
          <MarkerIcon>
            <GitBranchIcon />
          </MarkerIcon>
          <MarkerContent>Switched to a new branch</MarkerContent>
        </Marker>
        <Marker variant="separator">
          <MarkerContent>Conversation compacted</MarkerContent>
        </Marker>
      </Demo>
      <Demo name="Trace" use="What an assistant did: steps, tools, sources.">
        <Trace>
          <TraceLine>
            <TraceIcon>
              <SearchIcon />
            </TraceIcon>
            <TraceTitle>Searched 4 files</TraceTitle>
          </TraceLine>
          <TraceLine>
            <TraceIcon>
              <CircleCheckIcon />
            </TraceIcon>
            <TraceTitle>Ran the tests</TraceTitle>
          </TraceLine>
        </Trace>
      </Demo>
      <Demo name="Attachment" use="A file attached to a message.">
        <Attachment>
          <AttachmentMedia>
            <FileCodeIcon />
          </AttachmentMedia>
          <AttachmentContent>
            <AttachmentTitle>report.ts</AttachmentTitle>
            <AttachmentDescription>TypeScript · 12 KB</AttachmentDescription>
          </AttachmentContent>
          <AttachmentActions>
            <AttachmentAction aria-label="Remove report.ts">
              <XIcon />
            </AttachmentAction>
          </AttachmentActions>
        </Attachment>
      </Demo>
      <Demo name="Code block" use="Code with a copy button.">
        <CodeBlock>
          <CodeBlockHeader>
            <CodeBlockTitle>
              <FileCodeIcon />
              greet.ts
            </CodeBlockTitle>
            <CodeBlockActions>
              <CodeBlockCopyButton value={code} />
            </CodeBlockActions>
          </CodeBlockHeader>
          <CodeBlockContent lineNumbers>
            {code.split("\n").map((line, index) => (
              <CodeBlockLine key={index}>{line}</CodeBlockLine>
            ))}
          </CodeBlockContent>
        </CodeBlock>
      </Demo>
      <Demo name="Questionnaire" use="A few questions asked one at a time.">
        <Questionnaire
          defaultItem="size"
          items={questions}
          onSubmit={(event) => {
            event.preventDefault()
            notify.success("Answers saved.")
          }}
        >
          <QuestionnaireProgress />
          {questions.map((question) => (
            <QuestionnaireItem
              key={question.name}
              name={question.name}
              required
            >
              <QuestionnaireTitle>{question.title}</QuestionnaireTitle>
              <QuestionnaireDescription>
                {question.description}
              </QuestionnaireDescription>
              <QuestionnaireChoices>
                {question.choices.map((choice) => (
                  <QuestionnaireChoice key={choice.value} value={choice.value}>
                    {choice.label}
                  </QuestionnaireChoice>
                ))}
              </QuestionnaireChoices>
              <QuestionnaireError />
            </QuestionnaireItem>
          ))}
          <QuestionnaireActions>
            <QuestionnairePrevious />
            <QuestionnaireNext>Next</QuestionnaireNext>
            <QuestionnaireSubmit>Save</QuestionnaireSubmit>
          </QuestionnaireActions>
        </Questionnaire>
      </Demo>
    </>
  )
}
